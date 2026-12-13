# base:stc — method reference

Pinned source version: `5.0`. License: MIT.

<a id="example"></a>
## LMX example · `cregex_captures`

Compile the regular expression `(a)(b)`. Each group captures a part of the match. Reserve a slot for the entire match as well.

```lm2
MatchSlots:
    const: @seq\stc\cregex: expression
    return: int
    run:
        int: captures := seq\stc\cregex_captures(expression)
        return: captures + 1
```

Two groups plus the entire match require three slots.

[`cregex_captures`](#method-capi_db858b3d4647e394)

## Practical examples

- [Extract a value through a string view](#scenario-more_data_stc_string_view)

## Function examples

[`c_popcount`](#worked-capi_661e888bfe3d7e20) · [`cbits_size`](#worked-capi_19dd638b323e7de6) · [`cco_time`](#worked-capi_5dce750745df44fd) · [`crand32_real`](#worked-capi_69c44d1a57682945)

[`cregex_is_match`](#worked-capi_a445887439b85bbc) · [`csview_size`](#worked-capi_b94c8d68fe07fb64)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_9130f56d572409ce"></a>
## `GetSystemTimeAsFileTime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct__FILETIME` | Destination for the Windows system time in FILETIME representation. † |

**LMX result type:** `c_LINKC_void`.

```c
_c_LINKC void GetSystemTimeAsFileTime ( struct _FILETIME * )
```

**Native result:** `_c_LINKC void`.

**Call shape [`GetSystemTimeAsFileTime`](../seq.lm2#L7210):**

```lm2
seq\stc\GetSystemTimeAsFileTime(input_arg1)
```

Source: [coroutine.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-375) · [LMX adapter: seq.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7205)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_814d56ceb7aedb7d"></a>
## `Sleep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ulong` | Time interval in milliseconds for which the current thread yields execution. † |

**LMX result type:** `c_LINKC_void`.

```c
_c_LINKC void Sleep ( unsigned long )
```

**Native result:** `_c_LINKC void`.

**Call shape [`Sleep`](../seq.lm2#L7315):**

```lm2
seq\stc\Sleep(input_arg1)
```

Source: [coroutine.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-376) · [LMX adapter: seq.lm2:7310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7310)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_38783cc945abaa7f"></a>
## `c_basehash_n`

General functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @` | Input bytes whose hash is calculated. † |
| `len` | `isize` | Number of input bytes included in the hash. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t c_basehash_n ( const void * key , isize len )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`c_basehash_n`](../seq.lm2#L6228):**

```lm2
seq\stc\c_basehash_n(input_key input_len)
```

**Implementation in header:** [common.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-240) · [LMX adapter: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

Source: [common.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-238) · [LMX adapter: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220) · [common.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-240) · [LMX adapter: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_51fdf6d81b52c5ca"></a>
## `c_hash_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @` | Input bytes whose hash is calculated. † |
| `len` | `isize` | Number of input bytes included in the hash. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t c_hash_n ( const void * key , isize len )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`c_hash_n`](../seq.lm2#L6234):**

```lm2
seq\stc\c_hash_n(input_key input_len)
```

**Implementation in header:** [common.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-254) · [LMX adapter: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

Source: [common.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-254) · [LMX adapter: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6220)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_df58763885a12638"></a>
## `c_hash_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t c_hash_str ( const char * str )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`c_hash_str`](../seq.lm2#L5803):**

```lm2
seq\stc\c_hash_str(input_str)
```

**Implementation in header:** [common.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-263) · [LMX adapter: seq.lm2:5798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

Source: [common.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-263) · [LMX adapter: seq.lm2:5798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_0053192868758f75"></a>
## `c_next_pow2`

get next power of two

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `isize` | Integer capacity rounded up to a power of two. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize c_next_pow2 ( isize n )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`c_next_pow2`](../seq.lm2#L6083):**

```lm2
seq\stc\c_next_pow2(input_n)
```

**Implementation in header:** [common.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-285) · [LMX adapter: seq.lm2:6077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6077)

Source: [common.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-284) · [LMX adapter: seq.lm2:6077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6077) · [common.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-285) · [LMX adapter: seq.lm2:6077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6077)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_661e888bfe3d7e20"></a>
## `c_popcount`

Similar to boost::dynamic_bitset / std::bitset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `uintptr_t` | Integer word whose set bits are counted. † |

**LMX result type:** `int`.

```c
STC_INLINE int c_popcount ( uintptr_t x )
```

**Native result:** `STC_INLINE int`.

**Call shape [`c_popcount`](../seq.lm2#L7305):**

```lm2
seq\stc\c_popcount(input_x)
```

<a id="worked-capi_661e888bfe3d7e20"></a>
**LMX example · `c_popcount`**

Compare the result of `c_popcount` with a threshold of 16, including the boundary.

```lm2
int: measured := seq\stc\c_popcount(x)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

#include <stdio.h>
#include "cbits.h"

int main(void) {
cbits bset = cbits_with_size(23, true);
cbits_reset(&bset, 9);
cbits_resize(&bset, 43, false);

printf("%4d: ", (int)cbits_size(&bset));
c_forrange (i, cbits_size(&bset))
printf("%d", cbits_at(&bset, i));
puts("");
cbits_set(&bset, 28);
cbits_resize(&bset, 77, true);
cbits_resize(&bset, 93, false);
cbits_resize(&bset, 102, true);
cbits_set_value(&bset, 99, false);

printf("%4d: ", (int)cbits_size(&bset));
c_forrange (i, cbits_size(&bset))
printf("%d", cbits_at(&bset, i));
puts("");

cbits_drop(&bset);
}

</details>

**Implementation in header — source variants:** [cbits.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-73) · [LMX adapter: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299) · [cbits.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-75) · [LMX adapter: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299) · [cbits.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-77) · [LMX adapter: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299)

Source: [cbits.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-23) · [LMX adapter: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299) · [cbits.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-73) · [LMX adapter: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_1551b2ca9031f033"></a>
## `c_strnstrn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `slen` | `isize` | Length in bytes of the bounded text being searched. † |
| `needle` | `const: @char` | Byte sequence to locate within the bounded text. † |
| `nlen` | `isize` | Length in bytes of the searched-for sequence. † |

**LMX result type:** `@char`.

```c
STC_INLINE char * c_strnstrn ( const char * str , isize slen , const char * needle , isize nlen )
```

**Native result:** `STC_INLINE char *`.

**Call shape [`c_strnstrn`](../seq.lm2#L6176):**

```lm2
seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
```

**Implementation in header:** [common.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-296) · [LMX adapter: seq.lm2:6165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6165)

Source: [common.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-296) · [LMX adapter: seq.lm2:6165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_b7675553e296f0df"></a>
## `cbits_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `other` | `cbits` | Source bit array whose contents are copied. † |

**LMX result type:** `cbits`.

```c
STC_INLINE cbits cbits_clone ( cbits other )
```

**Native result:** `STC_INLINE cbits`.

**Call shape [`cbits_clone`](../seq.lm2#L5752):**

```lm2
seq\stc\cbits_clone(input_other)
```

**Implementation in header:** [cbits.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-169) · [LMX adapter: seq.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5747)

Source: [cbits.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-169) · [LMX adapter: seq.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5747)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_1ae857ae22428f05"></a>
## `cbits_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `other` | `const: @cbits` | Source bit array whose contents are copied. † |

**LMX result type:** `@cbits`.

```c
STC_INLINE cbits * cbits_copy ( cbits * self , const cbits * other )
```

**Native result:** `STC_INLINE cbits *`.

**Call shape [`cbits_copy`](../seq.lm2#L6467):**

```lm2
seq\stc\cbits_copy(input_self input_other)
```

**Implementation in header:** [cbits.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-175) · [LMX adapter: seq.lm2:6460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6460)

Source: [cbits.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-175) · [LMX adapter: seq.lm2:6460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6460)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_44a79a73547eb73d"></a>
## `cbits_drop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |

```c
STC_INLINE void cbits_drop ( cbits * self )
```

**Native result:** `STC_INLINE void`.

**Call shape [`cbits_drop`](../seq.lm2#L6967):**

```lm2
seq\stc\cbits_drop(input_self)
```

**Implementation in header:** [cbits.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-158) · [LMX adapter: seq.lm2:6963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6963)

Source: [cbits.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-158) · [LMX adapter: seq.lm2:6963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6963)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_f95f33144e9950e9"></a>
## `cbits_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |

**LMX result type:** `cbits`.

```c
STC_INLINE cbits cbits_move ( cbits * self )
```

**Native result:** `STC_INLINE cbits`.

**Call shape [`cbits_move`](../seq.lm2#L6959):**

```lm2
seq\stc\cbits_move(input_self)
```

**Implementation in header:** [cbits.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-203) · [LMX adapter: seq.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6954)

Source: [cbits.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-203) · [LMX adapter: seq.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6954)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_689b62b5f0aafd67"></a>
## `cbits_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `size` | `const: isize` | Logical number of bits in the resulting bit array. † |
| `value` | `const: native_bool` | Initial value assigned to newly created bits. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool cbits_resize ( cbits * self , const isize size , const bool value )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`cbits_resize`](../seq.lm2#L6433):**

```lm2
seq\stc\cbits_resize(input_self input_size input_value)
```

**Implementation in header:** [cbits.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-184) · [LMX adapter: seq.lm2:6424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6424)

Source: [cbits.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-184) · [LMX adapter: seq.lm2:6424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6424)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_fdef4e120a886653"></a>
## `cbits_set_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `value` | `const: native_bool` | Boolean value written to every bit in the array. † |

```c
STC_INLINE void cbits_set_all ( cbits * self , const bool value )
```

**Native result:** `STC_INLINE void`.

**Call shape [`cbits_set_all`](../seq.lm2#L6444):**

```lm2
seq\stc\cbits_set_all(input_self input_value)
```

**Implementation in header:** [cbits.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-251) · [LMX adapter: seq.lm2:6438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6438)

Source: [cbits.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-200) · [LMX adapter: seq.lm2:6438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6438)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_15f6c44e5086d162"></a>
## `cbits_set_pattern`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `pattern` | `const: uintptr_t` | Machine-word bit pattern repeated across the bit-array storage. † |

```c
STC_INLINE void cbits_set_pattern ( cbits * self , const uintptr_t pattern )
```

**Native result:** `STC_INLINE void`.

**Call shape [`cbits_set_pattern`](../seq.lm2#L6455):**

```lm2
seq\stc\cbits_set_pattern(input_self input_pattern)
```

**Implementation in header:** [cbits.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-254) · [LMX adapter: seq.lm2:6449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6449)

Source: [cbits.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-201) · [LMX adapter: seq.lm2:6449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6449)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_19dd638b323e7de6"></a>
## `cbits_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize cbits_size ( const cbits * self )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`cbits_size`](../seq.lm2#L7009):**

```lm2
seq\stc\cbits_size(input_self)
```

<a id="worked-capi_19dd638b323e7de6"></a>
**LMX example · `cbits_size`**

Collect the inputs of `cbits_size` in one method description.

```lm2
ReadCbitsSize:
    const: @seq\stc\cbits: self
    return: seq\stc\isize
    run:
        return: seq\stc\cbits_size(self)
```

Calling `run` yields a `isize` value that another method of the same input type can receive.

**Implementation in header:** [cbits.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-159) · [LMX adapter: seq.lm2:7004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7004)

Source: [cbits.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-159) · [LMX adapter: seq.lm2:7004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7004)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_114a3aa02750057c"></a>
## `cbits_take`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `other` | `cbits` | Bit array whose owned storage is transferred to the destination. † |

**LMX result type:** `@cbits`.

```c
STC_INLINE cbits * cbits_take ( cbits * self , cbits other )
```

**Native result:** `STC_INLINE cbits *`.

**Call shape [`cbits_take`](../seq.lm2#L6419):**

```lm2
seq\stc\cbits_take(input_self input_other)
```

**Implementation in header:** [cbits.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-161) · [LMX adapter: seq.lm2:6412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6412)

Source: [cbits.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-161) · [LMX adapter: seq.lm2:6412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6412)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_35d64d94bfc95728"></a>
## `cbits_with_pattern`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `const: isize` | Logical number of bits in the resulting bit array. † |
| `pattern` | `const: uintptr_t` | Machine-word bit pattern repeated across the bit-array storage. † |

**LMX result type:** `cbits`.

```c
STC_INLINE cbits cbits_with_pattern ( const isize size , const uintptr_t pattern )
```

**Native result:** `STC_INLINE cbits`.

**Call shape [`cbits_with_pattern`](../seq.lm2#L6215):**

```lm2
seq\stc\cbits_with_pattern(input_size input_pattern)
```

**Implementation in header:** [cbits.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-215) · [LMX adapter: seq.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6208)

Source: [cbits.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-215) · [LMX adapter: seq.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_ea60dd8195a9ff88"></a>
## `cbits_with_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `const: isize` | Logical number of bits in the resulting bit array. † |
| `value` | `const: native_bool` | Initial value assigned to newly created bits. † |

**LMX result type:** `cbits`.

```c
STC_INLINE cbits cbits_with_size ( const isize size , const bool value )
```

**Native result:** `STC_INLINE cbits`.

**Call shape [`cbits_with_size`](../seq.lm2#L6203):**

```lm2
seq\stc\cbits_with_size(input_size input_value)
```

**Implementation in header:** [cbits.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-209) · [LMX adapter: seq.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6196)

Source: [cbits.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-209) · [LMX adapter: seq.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_ea927c0bef9072f1"></a>
## `cco_make_timer_sec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sec` | `double` | Requested timer or sleep duration in seconds. † |

**LMX result type:** `cco_timer`.

```c
static inline cco_timer cco_make_timer_sec ( double sec )
```

**Native result:** `cco_timer`.

**Call shape [`cco_make_timer_sec`](../seq.lm2#L6030):**

```lm2
seq\stc\cco_make_timer_sec(input_sec)
```

**Implementation in header:** [coroutine.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-405) · [LMX adapter: seq.lm2:6025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6025)

Source: [coroutine.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-405) · [LMX adapter: seq.lm2:6025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_cf8202c195d3cbf8"></a>
## `cco_restart_timer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@cco_timer` | Coroutine timer state retaining the start time and requested duration. † |

```c
static inline void cco_restart_timer ( cco_timer * tm )
```

**Native result:** `void`.

**Call shape [`cco_restart_timer`](../seq.lm2#L6999):**

```lm2
seq\stc\cco_restart_timer(input_tm)
```

**Implementation in header:** [coroutine.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-415) · [LMX adapter: seq.lm2:6995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6995)

Source: [coroutine.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-415) · [LMX adapter: seq.lm2:6995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6995)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_b3d1291644c6a3f8"></a>
## `cco_sleep_sec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sec` | `double` | Requested timer or sleep duration in seconds. † |

```c
static inline void cco_sleep_sec ( double sec )
```

**Native result:** `void`.

**Call shape [`cco_sleep_sec`](../seq.lm2#L6038):**

```lm2
seq\stc\cco_sleep_sec(input_sec)
```

**Implementation in header — source variants:** [coroutine.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-384) · [LMX adapter: seq.lm2:6034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6034) · [coroutine.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-395) · [LMX adapter: seq.lm2:6034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6034)

Source: [coroutine.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-384) · [LMX adapter: seq.lm2:6034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6034)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_36502cebfb22ad23"></a>
## `cco_start_timer_sec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@cco_timer` | Coroutine timer state retaining the start time and requested duration. † |
| `sec` | `double` | Requested timer or sleep duration in seconds. † |

```c
static inline void cco_start_timer_sec ( cco_timer * tm , double sec )
```

**Native result:** `void`.

**Call shape [`cco_start_timer_sec`](../seq.lm2#L6478):**

```lm2
seq\stc\cco_start_timer_sec(input_tm input_sec)
```

**Implementation in header:** [coroutine.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-410) · [LMX adapter: seq.lm2:6472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6472)

Source: [coroutine.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-410) · [LMX adapter: seq.lm2:6472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6472)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_74261830af78f0a6"></a>
## `cco_taskrunner`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `co` | `@struct_cco_taskrunner` | Coroutine task-runner state retaining the active task and scheduler progress. † |

**LMX result type:** `int`.

```c
extern int cco_taskrunner ( struct cco_taskrunner * co )
```

**Native result:** `int`.

**Call shape [`cco_taskrunner`](../seq.lm2#L7220):**

```lm2
seq\stc\cco_taskrunner(input_co)
```

**Implementation in header:** [coroutine.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-258) · [LMX adapter: seq.lm2:7215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7215)

Source: [coroutine.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-241) · [LMX adapter: seq.lm2:7215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7215)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_5dce750745df44fd"></a>
## `cco_time`

64-bit value representing 1/10th usecs since Jan 1 1601, 00:00 UTC

### Arguments

No arguments.

**LMX result type:** `double`.

```c
static inline double cco_time ( void )
```

**Native result:** `double`.

**Call shape [`cco_time`](../seq.lm2#L6923):**

```lm2
seq\stc\cco_time()
```

<a id="worked-capi_5dce750745df44fd"></a>
**LMX example · `cco_time`**

Measure how far the result of `cco_time` lies from `reference`.

```lm2
double: observed := seq\stc\cco_time()
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header — source variants:** [coroutine.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-378) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917) · [coroutine.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-389) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

Source: [coroutine.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-378) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_283d1f997ad006b6"></a>
## `cco_timer_elapsed_sec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@cco_timer` | Coroutine timer state retaining the start time and requested duration. † |

**LMX result type:** `double`.

```c
static inline double cco_timer_elapsed_sec ( cco_timer * tm )
```

**Native result:** `double`.

**Call shape [`cco_timer_elapsed_sec`](../seq.lm2#L6977):**

```lm2
seq\stc\cco_timer_elapsed_sec(input_tm)
```

**Implementation in header:** [coroutine.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-423) · [LMX adapter: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

Source: [coroutine.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-423) · [LMX adapter: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_9849480239cc5025"></a>
## `cco_timer_expired`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@cco_timer` | Coroutine timer state retaining the start time and requested duration. † |

**LMX result type:** `native_bool`.

```c
static inline bool cco_timer_expired ( cco_timer * tm )
```

**Native result:** `bool`.

**Call shape [`cco_timer_expired`](../seq.lm2#L6991):**

```lm2
seq\stc\cco_timer_expired(input_tm)
```

**Implementation in header:** [coroutine.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-419) · [LMX adapter: seq.lm2:6986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6986)

Source: [coroutine.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-419) · [LMX adapter: seq.lm2:6986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6986)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_c101cba45f4f8ac1"></a>
## `cco_timer_remaining_sec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@cco_timer` | Coroutine timer state retaining the start time and requested duration. † |

**LMX result type:** `double`.

```c
static inline double cco_timer_remaining_sec ( cco_timer * tm )
```

**Native result:** `double`.

**Call shape [`cco_timer_remaining_sec`](../seq.lm2#L6982):**

```lm2
seq\stc\cco_timer_remaining_sec(input_tm)
```

**Implementation in header:** [coroutine.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-427) · [LMX adapter: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

Source: [coroutine.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-427) · [LMX adapter: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_e923c076bc8143ea"></a>
## `coption_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@coption` | output; must be initialized to coption_init() on first call |
| `argc` | `int` | Number of command-line entries in argv. † |
| `argv` | `@[]@char` | Command-line argument strings scanned for options. † |
| `shortopts` | `const: @char` | Short-option specification, including markers for required or optional option values. † |
| `longopts` | `const: @coption_long` | Long-option descriptor array containing names, value requirements and returned option codes. † |

**LMX result type:** `int`.

```c
static int coption_get ( coption * opt , int argc , char * argv [ ] , const char * shortopts , const coption_long * longopts )
```

**Result:** ASCII val for a short option; longopt.val for a long option;
-1 if argv[] is fully processed; '?' for an unknown option or
an ambiguous long option; ':' if an option argument is missing

**Call shape [`coption_get`](../seq.lm2#L6610):**

```lm2
seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
```

**Implementation in header:** [coption.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-108) · [LMX adapter: seq.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593)

Source: [coption.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-103) · [LMX adapter: seq.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593) · [coption.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-108) · [LMX adapter: seq.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_f228e61d8d6ee2da"></a>
## `coption_init`

### Arguments

No arguments.

**LMX result type:** `coption`.

```c
static inline coption coption_init ( void )
```

**Native result:** `coption`.

**Call shape [`coption_init`](../seq.lm2#L6914):**

```lm2
seq\stc\coption_init()
```

**Implementation in header:** [coption.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-89) · [LMX adapter: seq.lm2:6909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6909)

Source: [coption.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-89) · [LMX adapter: seq.lm2:6909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6909)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_f805820a4f496ba2"></a>
## `coption_permute_`

move argv[j] over n elements to the left

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `@[]@char` | In/out argument-pointer array in which one entry is moved left while intervening entries shift right. † |
| `j` | `int` | Index of the argument entry moved to the left. † |
| `n` | `int` | Number of positions by which argv[j] is moved to the left. † |

```c
static void coption_permute_ ( char * argv [ ] , int j , int n )
```

**Native result:** `void`.

**Call shape [`coption_permute_`](../seq.lm2#L6098):**

```lm2
seq\stc\coption_permute_(input_argv input_j input_n)
```

**Implementation in header:** [coption.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-95) · [LMX adapter: seq.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6088)

Source: [coption.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-94) · [LMX adapter: seq.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6088) · [coption.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-95) · [LMX adapter: seq.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6088)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_588cc6a864b59ec6"></a>
## `crand32_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint32_t` | Seed used to initialize the pseudorandom-number state. † |

**LMX result type:** `crand32`.

```c
STC_INLINE crand32 crand32_from ( uint32_t seed )
```

**Native result:** `STC_INLINE crand32`.

**Call shape [`crand32_from`](../seq.lm2#L7268):**

```lm2
seq\stc\crand32_from(input_seed)
```

**Implementation in header:** [random.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185) · [LMX adapter: seq.lm2:7263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7263)

Source: [random.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185) · [LMX adapter: seq.lm2:7263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7263)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:185 (stc: crand32_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185) · [LMX adapter: seq.lm2:7263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7263)


<a id="method-capi_ba45c3005f8eb2ca"></a>
## `crand32_make_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `low` | `int32_t` | Inclusive lower bound of the uniform integer distribution. † |
| `high` | `int32_t` | Inclusive upper bound of the uniform integer distribution. † |

**LMX result type:** `crand32_uniform_dist`.

```c
STC_INLINE crand32_uniform_dist crand32_make_uniform ( int32_t low , int32_t high )
```

**Native result:** `STC_INLINE crand32_uniform_dist`.

**Call shape [`crand32_make_uniform`](../seq.lm2#L6050):**

```lm2
seq\stc\crand32_make_uniform(input_low input_high)
```

**Implementation in header:** [random.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202) · [LMX adapter: seq.lm2:6043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6043)

Source: [random.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202) · [LMX adapter: seq.lm2:6043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6043)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:202 (stc: crand32_make_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202) · [LMX adapter: seq.lm2:6043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6043)


<a id="method-capi_69c44d1a57682945"></a>
## `crand32_real`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
STC_INLINE double crand32_real ( void )
```

**Native result:** `STC_INLINE double`.

**Call shape [`crand32_real`](../seq.lm2#L6928):**

```lm2
seq\stc\crand32_real()
```

<a id="worked-capi_69c44d1a57682945"></a>
**LMX example · `crand32_real`**

Measure how far the result of `crand32_real` lies from `reference`.

```lm2
double: observed := seq\stc\crand32_real()
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [random.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

Source: [random.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:191 (stc: crand32_real)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)


<a id="method-capi_a1d020e6e48bc2c1"></a>
## `crand32_real_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand32` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint32_t` | Sequence selector distinguishing independent random-generator streams. † |

**LMX result type:** `double`.

```c
STC_INLINE double crand32_real_r ( crand32 * rng , uint32_t stream )
```

**Native result:** `STC_INLINE double`.

**Call shape [`crand32_real_r`](../seq.lm2#L6632):**

```lm2
seq\stc\crand32_real_r(input_rng input_stream)
```

**Implementation in header:** [random.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174) · [LMX adapter: seq.lm2:6625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6625)

Source: [random.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174) · [LMX adapter: seq.lm2:6625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6625)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:174 (stc: crand32_real_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174) · [LMX adapter: seq.lm2:6625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6625)


<a id="method-capi_a502f5810dcd5c8a"></a>
## `crand32_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint32_t` | Seed used to initialize the pseudorandom-number state. † |

```c
STC_INLINE void crand32_seed ( uint32_t seed )
```

**Native result:** `STC_INLINE void`.

**Call shape [`crand32_seed`](../seq.lm2#L7276):**

```lm2
seq\stc\crand32_seed(input_seed)
```

**Implementation in header:** [random.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182) · [LMX adapter: seq.lm2:7272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7272)

Source: [random.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182) · [LMX adapter: seq.lm2:7272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7272)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:182 (stc: crand32_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182) · [LMX adapter: seq.lm2:7272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7272)


<a id="method-capi_2db2a89c1ea677e6"></a>
## `crand32_seed_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand32` | Mutable random-generator state advanced when values are drawn. † |
| `seed` | `uint32_t` | Seed used to initialize the pseudorandom-number state. † |

```c
STC_INLINE void crand32_seed_r ( crand32 * rng , uint32_t seed )
```

**Native result:** `STC_INLINE void`.

**Call shape [`crand32_seed_r`](../seq.lm2#L6621):**

```lm2
seq\stc\crand32_seed_r(input_rng input_seed)
```

**Implementation in header:** [random.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156) · [LMX adapter: seq.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

Source: [random.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156) · [LMX adapter: seq.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:156 (stc: crand32_seed_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156) · [LMX adapter: seq.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6615)


<a id="method-capi_dada9cb43f6a0463"></a>
## `crand32_uint`

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
STC_INLINE uint32_t crand32_uint ( void )
```

**Native result:** `STC_INLINE uint32_t`.

**Call shape [`crand32_uint`](../seq.lm2#L6941):**

```lm2
seq\stc\crand32_uint()
```

**Implementation in header:** [random.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188) · [LMX adapter: seq.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6936)

Source: [random.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188) · [LMX adapter: seq.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6936)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:188 (stc: crand32_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188) · [LMX adapter: seq.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6936)


<a id="method-capi_077602592beeda33"></a>
## `crand32_uint_r`

Minimum period length 2^32 per stream. 2^31 streams (odd numbers only)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand32` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint32_t` | Sequence selector distinguishing independent random-generator streams. † |

**LMX result type:** `uint32_t`.

```c
STC_INLINE uint32_t crand32_uint_r ( crand32 * rng , uint32_t stream )
```

**Native result:** `STC_INLINE uint32_t`.

**Call shape [`crand32_uint_r`](../seq.lm2#L6644):**

```lm2
seq\stc\crand32_uint_r(input_rng input_stream)
```

**Implementation in header:** [random.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165) · [LMX adapter: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636)

Source: [random.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-164) · [LMX adapter: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636) · [random.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165) · [LMX adapter: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:165 (stc: crand32_uint_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165) · [LMX adapter: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6636)


<a id="method-capi_434330eb371ca80d"></a>
## `crand32_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@crand32_uniform_dist` | Prepared uniform-distribution parameters containing the integer interval and sampling factors. † |

**LMX result type:** `int64_t`.

```c
STC_INLINE int64_t crand32_uniform ( crand32_uniform_dist * d )
```

**Native result:** `STC_INLINE int64_t`.

**Call shape [`crand32_uniform`](../seq.lm2#L7151):**

```lm2
seq\stc\crand32_uniform(input_d)
```

**Implementation in header:** [random.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217) · [LMX adapter: seq.lm2:7145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7145)

Source: [random.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217) · [LMX adapter: seq.lm2:7145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:217 (stc: crand32_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217) · [LMX adapter: seq.lm2:7145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7145)


<a id="method-capi_e0ff6eab63085cf2"></a>
## `crand32_uniform_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand32` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint32_t` | Sequence selector distinguishing independent random-generator streams. † |
| `d` | `@crand32_uniform_dist` | Prepared uniform-distribution parameters containing the integer interval and sampling factors. † |

**LMX result type:** `int32_t`.

```c
STC_INLINE int32_t crand32_uniform_r ( crand32 * rng , uint32_t stream , crand32_uniform_dist * d )
```

**Native result:** `STC_INLINE int32_t`.

**Call shape [`crand32_uniform_r`](../seq.lm2#L6659):**

```lm2
seq\stc\crand32_uniform_r(input_rng input_stream input_d)
```

**Implementation in header:** [random.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209) · [LMX adapter: seq.lm2:6649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6649)

Source: [random.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209) · [LMX adapter: seq.lm2:6649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6649)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:209 (stc: crand32_uniform_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209) · [LMX adapter: seq.lm2:6649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6649)


<a id="method-capi_baf3789147a850db"></a>
## `crand64_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

**LMX result type:** `crand64`.

```c
STC_INLINE crand64 crand64_from ( uint64_t seed )
```

**Native result:** `STC_INLINE crand64`.

**Call shape [`crand64_from`](../seq.lm2#L7286):**

```lm2
seq\stc\crand64_from(input_seed)
```

**Implementation in header:** [random.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102) · [LMX adapter: seq.lm2:7281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7281)

Source: [random.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102) · [LMX adapter: seq.lm2:7281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7281)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:102 (stc: crand64_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102) · [LMX adapter: seq.lm2:7281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7281)


<a id="method-capi_97f2b1aa7b0b2db4"></a>
## `crand64_make_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `low` | `int64_t` | Inclusive lower bound of the uniform integer distribution. † |
| `high` | `int64_t` | Inclusive upper bound of the uniform integer distribution. † |

**LMX result type:** `crand64_uniform_dist`.

```c
STC_INLINE crand64_uniform_dist crand64_make_uniform ( int64_t low , int64_t high )
```

**Native result:** `STC_INLINE crand64_uniform_dist`.

**Call shape [`crand64_make_uniform`](../seq.lm2#L6062):**

```lm2
seq\stc\crand64_make_uniform(input_low input_high)
```

**Implementation in header:** [random.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119) · [LMX adapter: seq.lm2:6055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6055)

Source: [random.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119) · [LMX adapter: seq.lm2:6055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6055)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:119 (stc: crand64_make_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119) · [LMX adapter: seq.lm2:6055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6055)


<a id="method-capi_79bc13c6d1ef2fbe"></a>
## `crand64_normal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@crand64_normal_dist` | Normal-distribution state containing mean, deviation and any cached sample. † |

**LMX result type:** `double`.

```c
STC_API double crand64_normal ( crand64_normal_dist * d )
```

**Native result:** `double`.

**Call shape [`crand64_normal`](../seq.lm2#L7161):**

```lm2
seq\stc\crand64_normal(input_d)
```

**Implementation in header:** [random.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-246) · [LMX adapter: seq.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7156)

Source: [random.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-43) · [LMX adapter: seq.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:43 (stc: crand64_normal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-43) · [LMX adapter: seq.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7156)


<a id="method-capi_0dd2972a7f0ae055"></a>
## `crand64_normal_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand64` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint64_t` | Sequence selector distinguishing independent random-generator streams. † |
| `d` | `@crand64_normal_dist` | Normal-distribution state containing mean, deviation and any cached sample. † |

**LMX result type:** `double`.

```c
STC_API double crand64_normal_r ( crand64 * rng , uint64_t stream , crand64_normal_dist * d )
```

**Native result:** `double`.

**Call shape [`crand64_normal_r`](../seq.lm2#L6707):**

```lm2
seq\stc\crand64_normal_r(input_rng input_stream input_d)
```

**Implementation in header:** [random.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-230) · [LMX adapter: seq.lm2:6698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6698)

Source: [random.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-44) · [LMX adapter: seq.lm2:6698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6698)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:44 (stc: crand64_normal_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-44) · [LMX adapter: seq.lm2:6698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6698)


<a id="method-capi_7aff763c7397aa02"></a>
## `crand64_real`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
STC_INLINE double crand64_real ( void )
```

**Native result:** `STC_INLINE double`.

**Call shape [`crand64_real`](../seq.lm2#L6933):**

```lm2
seq\stc\crand64_real()
```

**Implementation in header:** [random.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

Source: [random.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:108 (stc: crand64_real)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108) · [LMX adapter: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)


<a id="method-capi_94196b470a5677e0"></a>
## `crand64_real_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand64` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint64_t` | Sequence selector distinguishing independent random-generator streams. † |

**LMX result type:** `double`.

```c
STC_INLINE double crand64_real_r ( crand64 * rng , uint64_t stream )
```

**Native result:** `STC_INLINE double`.

**Call shape [`crand64_real_r`](../seq.lm2#L6681):**

```lm2
seq\stc\crand64_real_r(input_rng input_stream)
```

**Implementation in header:** [random.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91) · [LMX adapter: seq.lm2:6674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6674)

Source: [random.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91) · [LMX adapter: seq.lm2:6674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6674)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:91 (stc: crand64_real_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91) · [LMX adapter: seq.lm2:6674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6674)


<a id="method-capi_6e08cc81b5c9709b"></a>
## `crand64_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

```c
STC_INLINE void crand64_seed ( uint64_t seed )
```

**Native result:** `STC_INLINE void`.

**Call shape [`crand64_seed`](../seq.lm2#L7294):**

```lm2
seq\stc\crand64_seed(input_seed)
```

**Implementation in header:** [random.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99) · [LMX adapter: seq.lm2:7290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7290)

Source: [random.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99) · [LMX adapter: seq.lm2:7290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7290)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:99 (stc: crand64_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99) · [LMX adapter: seq.lm2:7290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7290)


<a id="method-capi_42d1258d700e3319"></a>
## `crand64_seed_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand64` | Mutable random-generator state advanced when values are drawn. † |
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

```c
STC_INLINE void crand64_seed_r ( crand64 * rng , uint64_t seed )
```

**Native result:** `STC_INLINE void`.

**Call shape [`crand64_seed_r`](../seq.lm2#L6670):**

```lm2
seq\stc\crand64_seed_r(input_rng input_seed)
```

**Implementation in header:** [random.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73) · [LMX adapter: seq.lm2:6664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

Source: [random.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73) · [LMX adapter: seq.lm2:6664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:73 (stc: crand64_seed_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73) · [LMX adapter: seq.lm2:6664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6664)


<a id="method-capi_705e426e5cdd70df"></a>
## `crand64_uint`

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
STC_INLINE uint64_t crand64_uint ( void )
```

**Native result:** `STC_INLINE uint64_t`.

**Call shape [`crand64_uint`](../seq.lm2#L6949):**

```lm2
seq\stc\crand64_uint()
```

**Implementation in header:** [random.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105) · [LMX adapter: seq.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6944)

Source: [random.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105) · [LMX adapter: seq.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6944)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:105 (stc: crand64_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105) · [LMX adapter: seq.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6944)


<a id="method-capi_0453ddda334a88dd"></a>
## `crand64_uint_r`

Minimum period length 2^64 per stream. 2^63 streams (odd numbers only)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand64` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint64_t` | Sequence selector distinguishing independent random-generator streams. † |

**LMX result type:** `uint64_t`.

```c
STC_INLINE uint64_t crand64_uint_r ( crand64 * rng , uint64_t stream )
```

**Native result:** `STC_INLINE uint64_t`.

**Call shape [`crand64_uint_r`](../seq.lm2#L6693):**

```lm2
seq\stc\crand64_uint_r(input_rng input_stream)
```

**Implementation in header:** [random.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82) · [LMX adapter: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685)

Source: [random.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-81) · [LMX adapter: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685) · [random.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82) · [LMX adapter: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:82 (stc: crand64_uint_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82) · [LMX adapter: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6685)


<a id="method-capi_011466c0fa53977e"></a>
## `crand64_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@crand64_uniform_dist` | Prepared uniform-distribution parameters containing the integer interval and sampling factors. † |

**LMX result type:** `int64_t`.

```c
STC_INLINE int64_t crand64_uniform ( crand64_uniform_dist * d )
```

**Native result:** `STC_INLINE int64_t`.

**Call shape [`crand64_uniform`](../seq.lm2#L7172):**

```lm2
seq\stc\crand64_uniform(input_d)
```

**Implementation in header:** [random.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149) · [LMX adapter: seq.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7166)

Source: [random.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149) · [LMX adapter: seq.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:149 (stc: crand64_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149) · [LMX adapter: seq.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7166)


<a id="method-capi_e00bcec216e13b67"></a>
## `crand64_uniform_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand64` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint64_t` | Sequence selector distinguishing independent random-generator streams. † |
| `d` | `@crand64_uniform_dist` | Prepared uniform-distribution parameters containing the integer interval and sampling factors. † |

**LMX result type:** `int64_t`.

```c
STC_INLINE int64_t crand64_uniform_r ( crand64 * rng , uint64_t stream , crand64_uniform_dist * d )
```

**Native result:** `STC_INLINE int64_t`.

**Call shape [`crand64_uniform_r`](../seq.lm2#L6722):**

```lm2
seq\stc\crand64_uniform_r(input_rng input_stream input_d)
```

**Implementation in header:** [random.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139) · [LMX adapter: seq.lm2:6712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6712)

Source: [random.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139) · [LMX adapter: seq.lm2:6712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6712)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: random.h:139 (stc: crand64_uniform_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139) · [LMX adapter: seq.lm2:6712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6712)


<a id="method-capi_db858b3d4647e394"></a>
## `cregex_captures`

number of capture groups in a regex pattern, excluding the full match capture (0)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |

**LMX result type:** `int`.

```c
int cregex_captures ( const cregex * re )
```

**Native result:** `int`.

**Call shape [`cregex_captures`](../seq.lm2#L7020):**

```lm2
seq\stc\cregex_captures(input_re)
```

**C implementation:** [cregex_prv.c:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1283)

Source: [cregex.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-108) · [LMX adapter: seq.lm2:7014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7014) · [cregex.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-109) · [LMX adapter: seq.lm2:7014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7014)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_3ec8f060c162d032"></a>
## `cregex_compile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_compile ( cregex * re , const char * pattern )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_compile`](../seq.lm2#L6734):**

```lm2
seq\stc\cregex_compile(input_re input_pattern)
```

**Implementation in header:** [cregex.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95) · [LMX adapter: seq.lm2:6727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6727)

Source: [cregex.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95) · [LMX adapter: seq.lm2:6727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6727)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_d90cde3232737fe3"></a>
## `cregex_compile_pro`

compile a regex from a pattern. return CREG_OK, or negative error code on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |
| `cflags` | `int` | Pattern-compilation flags such as case-insensitive or dot-matches-newline behaviour. † |

**LMX result type:** `int`.

```c
int cregex_compile_pro ( cregex * re , const char * pattern , int cflags )
```

**Native result:** `int`.

**Call shape [`cregex_compile_pro`](../seq.lm2#L6749):**

```lm2
seq\stc\cregex_compile_pro(input_re input_pattern input_cflags)
```

<details>
<summary>Details from the library documentation</summary>

---------------------------------------------------------------
API functions

</details>

**C implementation:** [cregex_prv.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1276)

Source: [cregex_prv.c:1271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1271) · [cregex.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-92) · [LMX adapter: seq.lm2:6739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6739) · [cregex.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-93) · [LMX adapter: seq.lm2:6739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6739)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_2b33d15869e33f3d"></a>
## `cregex_drop`

destroy regex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |

```c
void cregex_drop ( cregex * re )
```

**Native result:** `void`.

**Call shape [`cregex_drop`](../seq.lm2#L7182):**

```lm2
seq\stc\cregex_drop(input_re)
```

**C implementation:** [cregex_prv.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1340)

Source: [cregex.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-162) · [LMX adapter: seq.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7177) · [cregex.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-163) · [LMX adapter: seq.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7177)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_fe2b003e6a69ce59"></a>
## `cregex_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |

**LMX result type:** `cregex`.

```c
STC_INLINE cregex cregex_from ( const char * pattern )
```

**Native result:** `STC_INLINE cregex`.

**Call shape [`cregex_from`](../seq.lm2#L5785):**

```lm2
seq\stc\cregex_from(input_pattern)
```

**Implementation in header:** [cregex.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104) · [LMX adapter: seq.lm2:5780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5780)

Source: [cregex.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104) · [LMX adapter: seq.lm2:5780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5780)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_a445887439b85bbc"></a>
## `cregex_is_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool cregex_is_match ( const cregex * re , const char * input )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`cregex_is_match`](../seq.lm2#L6490):**

```lm2
seq\stc\cregex_is_match(input_re input_input)
```

<a id="worked-capi_a445887439b85bbc"></a>
**LMX example · `cregex_is_match`**

Record the answer from `cregex_is_match` and count true results.

```lm2
int: matches := 0
native_bool: flag := seq\stc\cregex_is_match(re input)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [cregex.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123) · [LMX adapter: seq.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6483)

Source: [cregex.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123) · [LMX adapter: seq.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6483)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_3b5387cc6267165d"></a>
## `cregex_make`

construct and return a regex from a pattern. return CREG_OK, or negative error code on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |
| `cflags` | `int` | Pattern-compilation flags such as case-insensitive or dot-matches-newline behaviour. † |

**LMX result type:** `cregex`.

```c
STC_INLINE cregex cregex_make ( const char * pattern , int cflags )
```

**Native result:** `STC_INLINE cregex`.

**Call shape [`cregex_make`](../seq.lm2#L6148):**

```lm2
seq\stc\cregex_make(input_pattern input_cflags)
```

**Implementation in header:** [cregex.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99) · [LMX adapter: seq.lm2:6140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6140)

Source: [cregex.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-98) · [LMX adapter: seq.lm2:6140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6140) · [cregex.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99) · [LMX adapter: seq.lm2:6140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_dd4c6120768043c4"></a>
## `cregex_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `@[]csview` | Output string-view array for the whole match and captured groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match ( const cregex * re , const char * input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match`](../seq.lm2#L6519):**

```lm2
seq\stc\cregex_match(input_re input_input input_match)
```

**Implementation in header:** [cregex.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120) · [LMX adapter: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

Source: [cregex.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120) · [LMX adapter: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_9a4e35cc19ed9451"></a>
## `cregex_match_aio`

match + compile RE pattern

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `@[]csview` | Output string-view array for the whole match and captured groups. † |

**LMX result type:** `int`.

```c
int cregex_match_aio ( const char * pattern , const char * input , csview match [ ] )
```

**Native result:** `int`.

**Call shape [`cregex_match_aio`](../seq.lm2#L6113):**

```lm2
seq\stc\cregex_match_aio(input_pattern input_input input_match)
```

**C implementation:** [cregex_prv.c:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1298)

Source: [cregex.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-138) · [LMX adapter: seq.lm2:6103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6103) · [cregex.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-139) · [LMX adapter: seq.lm2:6103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_e29bd49cbf965bf6"></a>
## `cregex_match_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `@[]csview` | In/out match views retaining the previous match and receiving the next match and capture groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match_next ( const cregex * re , const char * input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match_next`](../seq.lm2#L6527):**

```lm2
seq\stc\cregex_match_next(input_re input_input input_match)
```

**Implementation in header:** [cregex.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134) · [LMX adapter: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

Source: [cregex.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134) · [LMX adapter: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_c712bd4a776fdb20"></a>
## `cregex_match_next_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `@[]csview` | In/out match views retaining the previous match and receiving the next match and capture groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match_next_sv ( const cregex * re , csview input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match_next_sv`](../seq.lm2#L6581):**

```lm2
seq\stc\cregex_match_next_sv(input_re input_input input_match)
```

**Implementation in header:** [cregex.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126) · [LMX adapter: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

Source: [cregex.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126) · [LMX adapter: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_30b65a9b776c12cd"></a>
## `cregex_match_pro`

return CREG_OK, CREG_NOMATCH or CREG_MATCHERROR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `@[]csview` | Output string-view array for the whole match and captured groups. † |
| `mflags` | `int` | Match-search flags controlling how the compiled expression is applied. † |

**LMX result type:** `int`.

```c
int cregex_match_pro ( const cregex * re , const char * input , csview match [ ] , int mflags )
```

**Native result:** `int`.

**Call shape [`cregex_match_pro`](../seq.lm2#L6544):**

```lm2
seq\stc\cregex_match_pro(input_re input_input input_match input_mflags)
```

**C implementation:** [cregex_prv.c:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1288)

Source: [cregex.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-112) · [LMX adapter: seq.lm2:6532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6532) · [cregex.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-113) · [LMX adapter: seq.lm2:6532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6532)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_6f699756a2a890e5"></a>
## `cregex_match_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `@[]csview` | Output string-view array for the whole match and captured groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match_sv ( const cregex * re , csview input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match_sv`](../seq.lm2#L6588):**

```lm2
seq\stc\cregex_match_sv(input_re input_input input_match)
```

**Implementation in header:** [cregex.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115) · [LMX adapter: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

Source: [cregex.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115) · [LMX adapter: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6571)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_cfab0a381cc59115"></a>
## `cregex_replace`

replace const char* input with replace using regular expression pattern

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const: @char` | Replacement template inserted for a match, including supported capture references. † |

**LMX result type:** `cstr`.

```c
STC_INLINE cstr cregex_replace ( const cregex * re , const char * input , const char * replace )
```

**Native result:** `STC_INLINE cstr`.

**Call shape [`cregex_replace`](../seq.lm2#L6505):**

```lm2
seq\stc\cregex_replace(input_re input_input input_replace)
```

**Implementation in header:** [cregex.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147) · [LMX adapter: seq.lm2:6495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495)

Source: [cregex.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-146) · [LMX adapter: seq.lm2:6495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495) · [cregex.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147) · [LMX adapter: seq.lm2:6495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6495)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_47e226c366e5bcec"></a>
## `cregex_replace_aio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |
| `input` | `const: @char` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const: @char` | Replacement template inserted for a match, including supported capture references. † |

**LMX result type:** `cstr`.

```c
STC_INLINE cstr cregex_replace_aio ( const char * pattern , const char * input , const char * replace )
```

**Native result:** `STC_INLINE cstr`.

**Call shape [`cregex_replace_aio`](../seq.lm2#L5776):**

```lm2
seq\stc\cregex_replace_aio(input_pattern input_input input_replace)
```

**Implementation in header:** [cregex.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157) · [LMX adapter: seq.lm2:5767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5767)

Source: [cregex.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157) · [LMX adapter: seq.lm2:5767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5767)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_8713da8435ae9b33"></a>
## `cregex_replace_aio_pro`

replace + compile RE pattern, and extra arguments

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @char` | Regular-expression text to compile for matching or replacement. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const: @char` | Replacement template inserted for a match, including supported capture references. † |
| `count` | `int` | Maximum number of matches to replace. † |
| `transform` | `cregex_replace_aio_pro_transform_callback` | Optional callback converting a captured group into replacement text in the supplied result string. † |
| `crflags` | `int` | Combined pattern-compilation and replacement option flags. † |

**LMX result type:** `cstr`.

```c
cstr cregex_replace_aio_pro ( const char * pattern , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int crflags )
```

**Native result:** `cstr`.

**Call shape [`cregex_replace_aio_pro`](../seq.lm2#L6135):**

```lm2
seq\stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
```

**C implementation:** [cregex_prv.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1329)

Source: [cregex.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-153) · [LMX adapter: seq.lm2:6118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6118) · [cregex.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-154) · [LMX adapter: seq.lm2:6118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_9bc40a34a2ded929"></a>
## `cregex_replace_pro`

replace csview input with replace using regular expression pattern

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `const: @cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const: @char` | Replacement template inserted for a match, including supported capture references. † |
| `count` | `int` | Maximum number of matches to replace. † |
| `transform` | `cregex_replace_pro_transform_callback` | Optional callback converting a captured group into replacement text in the supplied result string. † |
| `rflags` | `int` | Replacement flags controlling match iteration and output construction. † |

**LMX result type:** `cstr`.

```c
cstr cregex_replace_pro ( const cregex * re , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int rflags )
```

**Native result:** `cstr`.

**Call shape [`cregex_replace_pro`](../seq.lm2#L6566):**

```lm2
seq\stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
```

**C implementation:** [cregex_prv.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1307)

Source: [cregex.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-142) · [LMX adapter: seq.lm2:6549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6549) · [cregex.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-143) · [LMX adapter: seq.lm2:6549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_d73ba06d5a316230"></a>
## `csview_advance`

csview is a non-zero-terminated string view.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `csview_iter` | UTF-8 iterator retaining the current character view and end position. † |
| `u8pos` | `isize` | Signed number of Unicode code points by which to advance the iterator. † |

**LMX result type:** `csview_iter`.

```c
csview_iter csview_advance ( csview_iter it , isize u8pos )
```

**Native result:** `csview_iter`.

**Call shape [`csview_advance`](../seq.lm2#L6407):**

```lm2
seq\stc\csview_advance(input_it input_u8pos)
```

**Implementation in header:** [csview.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-183) · [LMX adapter: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399)

Source: [csview.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-23) · [LMX adapter: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399) · [csview.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-36) · [LMX adapter: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:36 (stc: csview_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-36) · [LMX adapter: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6399)


<a id="method-capi_3d136fae3eabdd3e"></a>
## `csview_begin`

utf8 iterator

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `csview_iter`.

```c
STC_INLINE csview_iter csview_begin ( const csview * self )
```

**Native result:** `STC_INLINE csview_iter`.

**Call shape [`csview_begin`](../seq.lm2#L7031):**

```lm2
seq\stc\csview_begin(input_self)
```

**Implementation in header:** [csview.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

Source: [csview.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-108) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025) · [csview.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:109 (stc: csview_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)


<a id="method-capi_01bb36a15bdac590"></a>
## `csview_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

```c
STC_INLINE void csview_clear ( csview * self )
```

**Native result:** `STC_INLINE void`.

**Call shape [`csview_clear`](../seq.lm2#L7191):**

```lm2
seq\stc\csview_clear(input_self)
```

**Implementation in header:** [csview.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7187)

Source: [csview.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7187)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:48 (stc: csview_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48) · [LMX adapter: seq.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7187)


<a id="method-capi_4b3d9d7666f1931d"></a>
## `csview_cmp`

---- Container helper functions ----

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @csview` | One of the two borrowed string views being compared. † |
| `y` | `const: @csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int csview_cmp ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`csview_cmp`](../seq.lm2#L7057):**

```lm2
seq\stc\csview_cmp(input_x input_y)
```

**Implementation in header:** [csview.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

Source: [csview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049) · [csview.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:143 (stc: csview_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)


<a id="method-capi_d3f2372a5a2fcf13"></a>
## `csview_contains`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_contains ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_contains`](../seq.lm2#L6257):**

```lm2
seq\stc\csview_contains(input_sv input_str)
```

**Implementation in header:** [csview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:69 (stc: csview_contains)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_5d64417bf3d54354"></a>
## `csview_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `csview_iter`.

```c
STC_INLINE csview_iter csview_end ( const csview * self )
```

**Native result:** `STC_INLINE csview_iter`.

**Call shape [`csview_end`](../seq.lm2#L7036):**

```lm2
seq\stc\csview_end(input_self)
```

**Implementation in header:** [csview.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

Source: [csview.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:114 (stc: csview_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114) · [LMX adapter: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7025)


<a id="method-capi_ff9bba2b0e0578f8"></a>
## `csview_ends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_ends_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_ends_with`](../seq.lm2#L6263):**

```lm2
seq\stc\csview_ends_with(input_sv input_str)
```

**Implementation in header:** [csview.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:77 (stc: csview_ends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_15ed5985ac226be1"></a>
## `csview_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @csview` | One of the two borrowed string views being compared. † |
| `y` | `const: @csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_eq ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_eq`](../seq.lm2#L7074):**

```lm2
seq\stc\csview_eq(input_x input_y)
```

**Implementation in header:** [csview.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

Source: [csview.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:149 (stc: csview_eq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149) · [LMX adapter: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)


<a id="method-capi_04ddced93b6bd8e3"></a>
## `csview_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_equals ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_equals`](../seq.lm2#L6269):**

```lm2
seq\stc\csview_equals(input_sv input_str)
```

**Implementation in header:** [csview.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:55 (stc: csview_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_24e075150bf3ea2e"></a>
## `csview_equals_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv1` | `csview` | One of the two string views checked for equality. † |
| `sv2` | `csview` | One of the two string views checked for equality. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_equals_sv ( csview sv1 , csview sv2 )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_equals_sv`](../seq.lm2#L5964):**

```lm2
seq\stc\csview_equals_sv(input_sv1 input_sv2)
```

**Implementation in header:** [csview.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

Source: [csview.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:52 (stc: csview_equals_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)


<a id="method-capi_20db4cab7d6d259c"></a>
## `csview_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize csview_find ( csview sv , const char * str )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`csview_find`](../seq.lm2#L6246):**

```lm2
seq\stc\csview_find(input_sv input_str)
```

**Implementation in header:** [csview.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6239)

Source: [csview.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6239)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:66 (stc: csview_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66) · [LMX adapter: seq.lm2:6239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6239)


<a id="method-capi_1e7e1084a18d279c"></a>
## `csview_find_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `search` | `csview` | Bounded text sequence to locate within the source view. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize csview_find_sv ( csview sv , csview search )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`csview_find_sv`](../seq.lm2#L5982):**

```lm2
seq\stc\csview_find_sv(input_sv input_search)
```

**Implementation in header:** [csview.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5975)

Source: [csview.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5975)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:61 (stc: csview_find_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61) · [LMX adapter: seq.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5975)


<a id="method-capi_5d176f98dd5ad980"></a>
## `csview_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_from ( const char * str )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_from`](../seq.lm2#L5794):**

```lm2
seq\stc\csview_from(input_str)
```

**Implementation in header:** [csview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5789)

Source: [csview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5789)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:43 (stc: csview_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:5789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5789)


<a id="method-capi_9ca189933ffa8260"></a>
## `csview_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t csview_hash ( const csview * self )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`csview_hash`](../seq.lm2#L7045):**

```lm2
seq\stc\csview_hash(input_self)
```

**Implementation in header:** [csview.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58) · [LMX adapter: seq.lm2:7040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7040)

Source: [csview.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58) · [LMX adapter: seq.lm2:7040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7040)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:58 (stc: csview_hash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58) · [LMX adapter: seq.lm2:7040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7040)


<a id="method-capi_fa601d4c0760af48"></a>
## `csview_icmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @csview` | One of the two borrowed string views being compared. † |
| `y` | `const: @csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int csview_icmp ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`csview_icmp`](../seq.lm2#L7063):**

```lm2
seq\stc\csview_icmp(input_x input_y)
```

**Implementation in header:** [csview.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

Source: [csview.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:163 (stc: csview_icmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163) · [LMX adapter: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7049)


<a id="method-capi_cc02524c840fca3a"></a>
## `csview_iends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_iends_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_iends_with`](../seq.lm2#L6275):**

```lm2
seq\stc\csview_iends_with(input_sv input_str)
```

**Implementation in header:** [csview.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:171 (stc: csview_iends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_d9b68960329e4183"></a>
## `csview_ieq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @csview` | One of the two borrowed string views being compared. † |
| `y` | `const: @csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_ieq ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_ieq`](../seq.lm2#L7080):**

```lm2
seq\stc\csview_ieq(input_x input_y)
```

**Implementation in header:** [csview.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

Source: [csview.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:160 (stc: csview_ieq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160) · [LMX adapter: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7067)


<a id="method-capi_0c8577a3577edfec"></a>
## `csview_iequals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_iequals ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_iequals`](../seq.lm2#L6281):**

```lm2
seq\stc\csview_iequals(input_sv input_str)
```

**Implementation in header:** [csview.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:157 (stc: csview_iequals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_3f771b71a4b7c883"></a>
## `csview_iequals_sv`

---- case insensitive ----

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv1` | `csview` | One of the two string views checked for equality. † |
| `sv2` | `csview` | One of the two string views checked for equality. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_iequals_sv ( csview sv1 , csview sv2 )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_iequals_sv`](../seq.lm2#L5971):**

```lm2
seq\stc\csview_iequals_sv(input_sv1 input_sv2)
```

**Implementation in header:** [csview.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

Source: [csview.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-152) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957) · [csview.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:154 (stc: csview_iequals_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154) · [LMX adapter: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5957)


<a id="method-capi_b4c9b43d9ca46063"></a>
## `csview_is_empty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_is_empty ( csview sv )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_is_empty`](../seq.lm2#L6005):**

```lm2
seq\stc\csview_is_empty(input_sv)
```

**Implementation in header:** [csview.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

Source: [csview.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:50 (stc: csview_is_empty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50) · [LMX adapter: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)


<a id="method-capi_657acf5241be31c7"></a>
## `csview_istarts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_istarts_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_istarts_with`](../seq.lm2#L6287):**

```lm2
seq\stc\csview_istarts_with(input_sv input_str)
```

**Implementation in header:** [csview.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:166 (stc: csview_istarts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_b872d8deb60c3d3c"></a>
## `csview_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@csview_iter` | UTF-8 iterator retaining the current character view and end position. † |

```c
STC_INLINE void csview_next ( csview_iter * it )
```

**Native result:** `STC_INLINE void`.

**Call shape [`csview_next`](../seq.lm2#L7200):**

```lm2
seq\stc\csview_next(input_it)
```

**Implementation in header:** [csview.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7196)

Source: [csview.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:117 (stc: csview_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117) · [LMX adapter: seq.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7196)


<a id="method-capi_b94c8d68fe07fb64"></a>
## `csview_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize csview_size ( csview sv )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`csview_size`](../seq.lm2#L5991):**

```lm2
seq\stc\csview_size(input_sv)
```

<a id="worked-capi_b94c8d68fe07fb64"></a>
**LMX example · `csview_size`**

Collect the inputs of `csview_size` in one method description.

```lm2
ReadCsviewSize:
    seq\stc\csview: sv
    return: seq\stc\isize
    run:
        return: seq\stc\csview_size(sv)
```

Calling `run` yields a `isize` value that another method of the same input type can receive.

**Implementation in header:** [csview.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

Source: [csview.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:49 (stc: csview_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49) · [LMX adapter: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)


<a id="method-capi_387e1b17e88b626b"></a>
## `csview_slice`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `p1` | `isize` | Inclusive starting byte offset of the slice. † |
| `p2` | `isize` | Exclusive ending byte offset of the slice. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_slice ( csview sv , isize p1 , isize p2 )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_slice`](../seq.lm2#L6355):**

```lm2
seq\stc\csview_slice(input_sv input_p1 input_p2)
```

**Implementation in header:** [csview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6346)

Source: [csview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:89 (stc: csview_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6346)


<a id="method-capi_275877dc7eb8208f"></a>
## `csview_starts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_starts_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_starts_with`](../seq.lm2#L6293):**

```lm2
seq\stc\csview_starts_with(input_sv input_str)
```

**Implementation in header:** [csview.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

Source: [csview.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:72 (stc: csview_starts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72) · [LMX adapter: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6250)


<a id="method-capi_752c9c7fd337df97"></a>
## `csview_subview`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `pos` | `isize` | Starting byte offset of the requested view. † |
| `len` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_subview ( csview sv , isize pos , isize len )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_subview`](../seq.lm2#L6368):**

```lm2
seq\stc\csview_subview(input_sv input_pos input_len)
```

**Implementation in header:** [csview.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6359)

Source: [csview.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:82 (stc: csview_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82) · [LMX adapter: seq.lm2:6359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6359)


<a id="method-capi_583fb1001eb866f5"></a>
## `csview_subview_pro`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `pos` | `isize` | Starting byte offset of the requested view. † |
| `n` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `csview`.

```c
csview csview_subview_pro ( csview sv , isize pos , isize n )
```

**Native result:** `csview`.

**Call shape [`csview_subview_pro`](../seq.lm2#L6381):**

```lm2
seq\stc\csview_subview_pro(input_sv input_pos input_n)
```

**Implementation in header:** [csview.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-193) · [LMX adapter: seq.lm2:6372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6372)

Source: [csview.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-37) · [LMX adapter: seq.lm2:6372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:37 (stc: csview_subview_pro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-37) · [LMX adapter: seq.lm2:6372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6372)


<a id="method-capi_aa7872e77a77c67f"></a>
## `csview_tail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `len` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_tail ( csview sv , isize len )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_tail`](../seq.lm2#L6319):**

```lm2
seq\stc\csview_tail(input_sv input_len)
```

**Implementation in header:** [csview.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6312)

Source: [csview.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6312)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:105 (stc: csview_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105) · [LMX adapter: seq.lm2:6312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6312)


<a id="method-capi_5fce2c51790b68de"></a>
## `csview_token`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `sep` | `const: @char` | Text separator delimiting successive tokens. † |
| `pos` | `@isize` | In/out byte offset indicating where the next token scan begins. † |

**LMX result type:** `csview`.

```c
csview csview_token ( csview sv , const char * sep , isize * pos )
```

**Native result:** `csview`.

**Call shape [`csview_token`](../seq.lm2#L6307):**

```lm2
seq\stc\csview_token(input_sv input_sep input_pos)
```

**Implementation in header:** [csview.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-204) · [LMX adapter: seq.lm2:6298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6298)

Source: [csview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:6298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6298)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:38 (stc: csview_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:6298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6298)


<a id="method-capi_aec28bc82f1ddabd"></a>
## `csview_trim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_trim ( csview sv )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_trim`](../seq.lm2#L5943):**

```lm2
seq\stc\csview_trim(input_sv)
```

**Implementation in header:** [csview.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

Source: [csview.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:102 (stc: csview_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

<a id="scenario-more_data_stc_string_view"></a>
**Extract a value through a string view**

A csview stores a text address and length without copying. Trim surrounding spaces and select the value after the equals sign.

```lm3
include: "../bindings/seq.lm2"
include: "../bindings/standard.lm2"

StcStringView:
    return: int
    run:
        []char: input := "  color=blue  \0"
        seq\stc\csview: text := seq\csview_trim(seq\csview_from(@input[0]))
        seq\stc\isize: split := seq\csview_find(text, "=")
        Standard\assert(split = 5)
        seq\stc\csview: value := seq\csview_subview(text, split + 1, text\size - split - 1)
        Standard\assert(value\size = 4 && seq\csview_equals(value, "blue"))
        Standard\assert(Standard\strcmp(@input[0], "  color=blue  ") = 0)
        Standard\puts("color: blue")
        return: 0
```

The original text is unchanged; the value view equals blue and spans four bytes. Each view remains valid while its source text is alive.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.lm3&lang=en&ref=main#line-1)


<a id="method-capi_213874c493ba56e7"></a>
## `csview_trim_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_trim_end ( csview sv )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_trim_end`](../seq.lm2#L5948):**

```lm2
seq\stc\csview_trim_end(input_sv)
```

**Implementation in header:** [csview.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

Source: [csview.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:99 (stc: csview_trim_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)


<a id="method-capi_c326b2858b44109e"></a>
## `csview_trim_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_trim_start ( csview sv )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_trim_start`](../seq.lm2#L5953):**

```lm2
seq\stc\csview_trim_start(input_sv)
```

**Implementation in header:** [csview.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

Source: [csview.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:96 (stc: csview_trim_start)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96) · [LMX adapter: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5938)


<a id="method-capi_0e643c6b67ea4204"></a>
## `csview_u8_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |

**LMX result type:** `csview_iter`.

```c
csview_iter csview_u8_at ( csview sv , isize u8pos )
```

**Native result:** `csview_iter`.

**Call shape [`csview_u8_at`](../seq.lm2#L6341):**

```lm2
seq\stc\csview_u8_at(input_sv input_u8pos)
```

**Implementation in header:** [csview.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-231) · [LMX adapter: seq.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6334)

Source: [csview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6334)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:41 (stc: csview_u8_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6334)


<a id="method-capi_745660c36cb4cebd"></a>
## `csview_u8_from`

utf8

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |
| `u8len` | `isize` | Number of Unicode code points to include in the resulting view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_u8_from ( const char * str , isize u8pos , isize u8len )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_u8_from`](../seq.lm2#L6191):**

```lm2
seq\stc\csview_u8_from(input_str input_u8pos input_u8len)
```

**Implementation in header:** [csview.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181)

Source: [csview.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-123) · [LMX adapter: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181) · [csview.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:124 (stc: csview_u8_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124) · [LMX adapter: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6181)


<a id="method-capi_4a7b1db97cc467fa"></a>
## `csview_u8_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize csview_u8_size ( csview sv )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`csview_u8_size`](../seq.lm2#L5996):**

```lm2
seq\stc\csview_u8_size(input_sv)
```

**Implementation in header:** [csview.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

Source: [csview.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:127 (stc: csview_u8_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127) · [LMX adapter: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5986)


<a id="method-capi_653e4eea2dc7f258"></a>
## `csview_u8_subview`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |
| `u8len` | `isize` | Number of Unicode code points to include in the resulting view. † |

**LMX result type:** `csview`.

```c
csview csview_u8_subview ( csview sv , isize u8pos , isize u8len )
```

**Native result:** `csview`.

**Call shape [`csview_u8_subview`](../seq.lm2#L6394):**

```lm2
seq\stc\csview_u8_subview(input_sv input_u8pos input_u8len)
```

**Implementation in header:** [csview.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-213) · [LMX adapter: seq.lm2:6385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6385)

Source: [csview.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-39) · [LMX adapter: seq.lm2:6385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:39 (stc: csview_u8_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-39) · [LMX adapter: seq.lm2:6385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6385)


<a id="method-capi_0b3dbbcd329b9350"></a>
## `csview_u8_tail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8len` | `isize` | Number of Unicode code points to include in the resulting view. † |

**LMX result type:** `csview`.

```c
csview csview_u8_tail ( csview sv , isize u8len )
```

**Native result:** `csview`.

**Call shape [`csview_u8_tail`](../seq.lm2#L6330):**

```lm2
seq\stc\csview_u8_tail(input_sv input_u8len)
```

**Implementation in header:** [csview.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-223) · [LMX adapter: seq.lm2:6323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6323)

Source: [csview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6323)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:40 (stc: csview_u8_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:6323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6323)


<a id="method-capi_1cafc644f0651393"></a>
## `csview_u8_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_u8_valid ( csview sv )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_u8_valid`](../seq.lm2#L6010):**

```lm2
seq\stc\csview_u8_valid(input_sv)
```

**Implementation in header:** [csview.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

Source: [csview.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:130 (stc: csview_u8_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130) · [LMX adapter: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6000)


<a id="method-capi_3e2d0ff770cd8847"></a>
## `csview_with_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `n` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_with_n ( const char * str , isize n )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_with_n`](../seq.lm2#L6160):**

```lm2
seq\stc\csview_with_n(input_str input_n)
```

**Implementation in header:** [csview.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:6153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6153)

Source: [csview.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:6153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6153)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: csview.h:45 (stc: csview_with_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45) · [LMX adapter: seq.lm2:6153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6153)


<a id="method-capi_aa707f0518b2dce5"></a>
## `zsview_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `zsview_iter` | UTF-8 iterator retaining the current character view and end position. † |
| `u8pos` | `isize` | Signed number of Unicode code points by which to advance the iterator. † |

**LMX result type:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_advance ( zsview_iter it , isize u8pos )
```

**Native result:** `STC_INLINE zsview_iter`.

**Call shape [`zsview_advance`](../seq.lm2#L6905):**

```lm2
seq\stc\zsview_advance(input_it input_u8pos)
```

**Implementation in header:** [zsview.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6898)

Source: [zsview.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6898)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:132 (stc: zsview_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132) · [LMX adapter: seq.lm2:6898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6898)


<a id="method-capi_4bc26f6ed19700b1"></a>
## `zsview_begin`

utf8 iterator

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_begin ( const zsview * self )
```

**Native result:** `STC_INLINE zsview_iter`.

**Call shape [`zsview_begin`](../seq.lm2#L7101):**

```lm2
seq\stc\zsview_begin(input_self)
```

**Implementation in header:** [zsview.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

Source: [zsview.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-116) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095) · [zsview.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:118 (stc: zsview_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)


<a id="method-capi_ae80b219be7f75b2"></a>
## `zsview_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

```c
STC_INLINE void zsview_clear ( zsview * self )
```

**Native result:** `STC_INLINE void`.

**Call shape [`zsview_clear`](../seq.lm2#L7229):**

```lm2
seq\stc\zsview_clear(input_self)
```

**Implementation in header:** [zsview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:7225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7225)

Source: [zsview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:7225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:40 (stc: zsview_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40) · [LMX adapter: seq.lm2:7225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7225)


<a id="method-capi_313a8960ccc33efe"></a>
## `zsview_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @zsview` | One of the two borrowed string views being compared. † |
| `y` | `const: @zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int zsview_cmp ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`zsview_cmp`](../seq.lm2#L7117):**

```lm2
seq\stc\zsview_cmp(input_x input_y)
```

**Implementation in header:** [zsview.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

Source: [zsview.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:144 (stc: zsview_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144) · [LMX adapter: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)


<a id="method-capi_ddef91d1870be468"></a>
## `zsview_contains`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_contains ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_contains`](../seq.lm2#L6772):**

```lm2
seq\stc\zsview_contains(input_zs input_str)
```

**Implementation in header:** [zsview.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:56 (stc: zsview_contains)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_189a69e58ea3202f"></a>
## `zsview_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_end ( const zsview * self )
```

**Native result:** `STC_INLINE zsview_iter`.

**Call shape [`zsview_end`](../seq.lm2#L7106):**

```lm2
seq\stc\zsview_end(input_self)
```

**Implementation in header:** [zsview.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

Source: [zsview.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:122 (stc: zsview_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122) · [LMX adapter: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7095)


<a id="method-capi_a31a14c088f2437a"></a>
## `zsview_ends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_ends_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_ends_with`](../seq.lm2#L6778):**

```lm2
seq\stc\zsview_ends_with(input_zs input_str)
```

**Implementation in header:** [zsview.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:64 (stc: zsview_ends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_de69d05c1d0a0a8b"></a>
## `zsview_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @zsview` | One of the two borrowed string views being compared. † |
| `y` | `const: @zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_eq ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_eq`](../seq.lm2#L7134):**

```lm2
seq\stc\zsview_eq(input_x input_y)
```

**Implementation in header:** [zsview.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

Source: [zsview.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:147 (stc: zsview_eq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147) · [LMX adapter: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)


<a id="method-capi_1e8b8d2dc389e58d"></a>
## `zsview_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_equals ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_equals`](../seq.lm2#L6784):**

```lm2
seq\stc\zsview_equals(input_zs input_str)
```

**Implementation in header:** [zsview.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:46 (stc: zsview_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_4c22d142ffd86b50"></a>
## `zsview_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `search` | `const: @char` | Zero-terminated substring to locate within the source view. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize zsview_find ( zsview zs , const char * search )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`zsview_find`](../seq.lm2#L6761):**

```lm2
seq\stc\zsview_find(input_zs input_search)
```

**Implementation in header:** [zsview.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6754)

Source: [zsview.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6754)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:51 (stc: zsview_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51) · [LMX adapter: seq.lm2:6754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6754)


<a id="method-capi_3cc4a3f619bb1c22"></a>
## `zsview_from`

zsview is a zero-terminated string view.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_from ( const char * str )
```

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_from`](../seq.lm2#L5813):**

```lm2
seq\stc\zsview_from(input_str)
```

**Implementation in header:** [zsview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807)

Source: [zsview.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-24) · [LMX adapter: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807) · [zsview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:38 (stc: zsview_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38) · [LMX adapter: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5807)


<a id="method-capi_0997938dae921cc8"></a>
## `zsview_from_pos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `pos` | `isize` | Starting byte offset of the requested view. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_from_pos ( zsview zs , isize pos )
```

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_from_pos`](../seq.lm2#L6832):**

```lm2
seq\stc\zsview_from_pos(input_zs input_pos)
```

**Implementation in header:** [zsview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6825)

Source: [zsview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6825)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:69 (stc: zsview_from_pos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69) · [LMX adapter: seq.lm2:6825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6825)


<a id="method-capi_1eadc6a5e8253623"></a>
## `zsview_hash`

---- Container helper functions ----

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t zsview_hash ( const zsview * self )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`zsview_hash`](../seq.lm2#L7091):**

```lm2
seq\stc\zsview_hash(input_self)
```

**Implementation in header:** [zsview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

Source: [zsview.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-139) · [LMX adapter: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085) · [zsview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:141 (stc: zsview_hash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141) · [LMX adapter: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7085)


<a id="method-capi_7dd94195be578dd7"></a>
## `zsview_icmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @zsview` | One of the two borrowed string views being compared. † |
| `y` | `const: @zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int zsview_icmp ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`zsview_icmp`](../seq.lm2#L7123):**

```lm2
seq\stc\zsview_icmp(input_x input_y)
```

**Implementation in header:** [zsview.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

Source: [zsview.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:150 (stc: zsview_icmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150) · [LMX adapter: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7110)


<a id="method-capi_a18c1cc8219d39cc"></a>
## `zsview_iends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_iends_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_iends_with`](../seq.lm2#L6790):**

```lm2
seq\stc\zsview_iends_with(input_zs input_str)
```

**Implementation in header:** [zsview.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:164 (stc: zsview_iends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_42b2fbbd775bb905"></a>
## `zsview_ieq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: @zsview` | One of the two borrowed string views being compared. † |
| `y` | `const: @zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_ieq ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_ieq`](../seq.lm2#L7140):**

```lm2
seq\stc\zsview_ieq(input_x input_y)
```

**Implementation in header:** [zsview.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

Source: [zsview.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:153 (stc: zsview_ieq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153) · [LMX adapter: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7127)


<a id="method-capi_a1cafb48086e35fb"></a>
## `zsview_iequals`

---- case insensitive ----

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_iequals ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_iequals`](../seq.lm2#L6797):**

```lm2
seq\stc\zsview_iequals(input_zs input_str)
```

**Implementation in header:** [zsview.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-156) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765) · [zsview.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:158 (stc: zsview_iequals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_185bf56015495ce5"></a>
## `zsview_is_empty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_is_empty ( zsview zs )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_is_empty`](../seq.lm2#L7358):**

```lm2
seq\stc\zsview_is_empty(input_zs)
```

**Implementation in header:** [zsview.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

Source: [zsview.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:44 (stc: zsview_is_empty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44) · [LMX adapter: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)


<a id="method-capi_5e0d76d4cd08a870"></a>
## `zsview_istarts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_istarts_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_istarts_with`](../seq.lm2#L6803):**

```lm2
seq\stc\zsview_istarts_with(input_zs input_str)
```

**Implementation in header:** [zsview.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:161 (stc: zsview_istarts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_655c188e57b823e5"></a>
## `zsview_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@zsview_iter` | UTF-8 iterator retaining the current character view and end position. † |

```c
STC_INLINE void zsview_next ( zsview_iter * it )
```

**Native result:** `STC_INLINE void`.

**Call shape [`zsview_next`](../seq.lm2#L7238):**

```lm2
seq\stc\zsview_next(input_it)
```

**Implementation in header:** [zsview.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:7234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7234)

Source: [zsview.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:7234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:126 (stc: zsview_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126) · [LMX adapter: seq.lm2:7234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7234)


<a id="method-capi_8db705bcad6c6b45"></a>
## `zsview_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize zsview_size ( zsview zs )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`zsview_size`](../seq.lm2#L7344):**

```lm2
seq\stc\zsview_size(input_zs)
```

**Implementation in header:** [zsview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

Source: [zsview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:43 (stc: zsview_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43) · [LMX adapter: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)


<a id="method-capi_abef0db42d236df5"></a>
## `zsview_starts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_starts_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_starts_with`](../seq.lm2#L6809):**

```lm2
seq\stc\zsview_starts_with(input_zs input_str)
```

**Implementation in header:** [zsview.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

Source: [zsview.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:59 (stc: zsview_starts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59) · [LMX adapter: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6765)


<a id="method-capi_a5fa3b3065e55844"></a>
## `zsview_subview`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `pos` | `isize` | Starting byte offset of the requested view. † |
| `len` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview zsview_subview ( zsview zs , isize pos , isize len )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`zsview_subview`](../seq.lm2#L6880):**

```lm2
seq\stc\zsview_subview(input_zs input_pos input_len)
```

**Implementation in header:** [zsview.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6871)

Source: [zsview.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:74 (stc: zsview_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74) · [LMX adapter: seq.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6871)


<a id="method-capi_f49e0e27f4ddd469"></a>
## `zsview_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview zsview_sv ( zsview zs )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`zsview_sv`](../seq.lm2#L7335):**

```lm2
seq\stc\zsview_sv(input_zs)
```

**Implementation in header:** [zsview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7330)

Source: [zsview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:41 (stc: zsview_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41) · [LMX adapter: seq.lm2:7330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7330)


<a id="method-capi_0b8daca597e9fd9e"></a>
## `zsview_tail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `len` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_tail ( zsview zs , isize len )
```

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_tail`](../seq.lm2#L6821):**

```lm2
seq\stc\zsview_tail(input_zs input_len)
```

**Implementation in header:** [zsview.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6814)

Source: [zsview.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6814)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:80 (stc: zsview_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80) · [LMX adapter: seq.lm2:6814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6814)


<a id="method-capi_d8b997bdefb1b10c"></a>
## `zsview_u8_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |

**LMX result type:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_u8_at ( zsview zs , isize u8pos )
```

**Native result:** `STC_INLINE zsview_iter`.

**Call shape [`zsview_u8_at`](../seq.lm2#L6866):**

```lm2
seq\stc\zsview_u8_at(input_zs input_u8pos)
```

**Implementation in header:** [zsview.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

Source: [zsview.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:103 (stc: zsview_u8_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103) · [LMX adapter: seq.lm2:6859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6859)


<a id="method-capi_9a099be311f3148f"></a>
## `zsview_u8_from_pos`

utf8

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_u8_from_pos ( zsview zs , isize u8pos )
```

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_u8_from_pos`](../seq.lm2#L6855):**

```lm2
seq\stc\zsview_u8_from_pos(input_zs input_u8pos)
```

**Implementation in header:** [zsview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847)

Source: [zsview.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-87) · [LMX adapter: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847) · [zsview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:89 (stc: zsview_u8_from_pos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89) · [LMX adapter: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6847)


<a id="method-capi_bc5903e309f36dba"></a>
## `zsview_u8_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize zsview_u8_size ( zsview zs )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`zsview_u8_size`](../seq.lm2#L7349):**

```lm2
seq\stc\zsview_u8_size(input_zs)
```

**Implementation in header:** [zsview.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

Source: [zsview.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:110 (stc: zsview_u8_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110) · [LMX adapter: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7339)


<a id="method-capi_c0b7cdca53591efd"></a>
## `zsview_u8_subview`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |
| `u8len` | `isize` | Number of Unicode code points to include in the resulting view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview zsview_u8_subview ( zsview zs , isize u8pos , isize u8len )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`zsview_u8_subview`](../seq.lm2#L6893):**

```lm2
seq\stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
```

**Implementation in header:** [zsview.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6884)

Source: [zsview.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:100 (stc: zsview_u8_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100) · [LMX adapter: seq.lm2:6884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6884)


<a id="method-capi_8d2553e3a876bd47"></a>
## `zsview_u8_tail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8len` | `isize` | Number of Unicode code points to include in the resulting view. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_u8_tail ( zsview zs , isize u8len )
```

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_u8_tail`](../seq.lm2#L6843):**

```lm2
seq\stc\zsview_u8_tail(input_zs input_u8len)
```

**Implementation in header:** [zsview.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6836)

Source: [zsview.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6836)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:92 (stc: zsview_u8_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92) · [LMX adapter: seq.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6836)


<a id="method-capi_73054bf93fa29d78"></a>
## `zsview_u8_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_u8_valid ( zsview zs )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_u8_valid`](../seq.lm2#L7363):**

```lm2
seq\stc\zsview_u8_valid(input_zs)
```

**Implementation in header:** [zsview.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

Source: [zsview.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [C source: zsview.h:113 (stc: zsview_u8_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113) · [LMX adapter: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7353)
