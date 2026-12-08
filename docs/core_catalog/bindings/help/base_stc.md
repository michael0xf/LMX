# base:stc — method reference

Pinned source version: `5.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`GetSystemTimeAsFileTime`](../seq.lm2#L7336):**

```lm2
seq\stc\GetSystemTimeAsFileTime(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [coroutine.h:375](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L375)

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

**Call shape [`Sleep`](../seq.lm2#L7441):**

```lm2
seq\stc\Sleep(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [coroutine.h:376](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L376)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_38783cc945abaa7f"></a>
## `c_basehash_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_void_ptr` | Input bytes whose hash is calculated. † |
| `len` | `isize` | Number of input bytes included in the hash. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t c_basehash_n ( const void * key , isize len )
```

General functions

**Native result:** `STC_INLINE size_t`.

**Call shape [`c_basehash_n`](../seq.lm2#L6363):**

```lm2
seq\stc\c_basehash_n(input_key input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [common.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-240)

Source: [common.h:238](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L238) · [common.h:240](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L240)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_51fdf6d81b52c5ca"></a>
## `c_hash_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_void_ptr` | Input bytes whose hash is calculated. † |
| `len` | `isize` | Number of input bytes included in the hash. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t c_hash_n ( const void * key , isize len )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`c_hash_n`](../seq.lm2#L6369):**

```lm2
seq\stc\c_hash_n(input_key input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [common.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-254)

Source: [common.h:254](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_df58763885a12638"></a>
## `c_hash_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t c_hash_str ( const char * str )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`c_hash_str`](../seq.lm2#L5890):**

```lm2
seq\stc\c_hash_str(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [common.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-263)

Source: [common.h:263](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L263)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_0053192868758f75"></a>
## `c_next_pow2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `isize` | Integer capacity rounded up to a power of two. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize c_next_pow2 ( isize n )
```

get next power of two

**Native result:** `STC_INLINE isize`.

**Call shape [`c_next_pow2`](../seq.lm2#L6220):**

```lm2
seq\stc\c_next_pow2(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [common.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-285)

Source: [common.h:284](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L284) · [common.h:285](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L285)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_661e888bfe3d7e20"></a>
## `c_popcount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `uintptr_t` | Integer word whose set bits are counted. † |

**LMX result type:** `int`.

```c
STC_INLINE int c_popcount ( uintptr_t x )
```

Similar to boost::dynamic_bitset / std::bitset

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

**Native result:** `STC_INLINE int`.

**Call shape [`c_popcount`](../seq.lm2#L7431):**

```lm2
seq\stc\c_popcount(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cbits.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-73) · [cbits.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-75) · [cbits.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-77)

Source: [cbits.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L23) · [cbits.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_1551b2ca9031f033"></a>
## `c_strnstrn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `slen` | `isize` | Length in bytes of the bounded text being searched. † |
| `needle` | `const_char_ptr` | Byte sequence to locate within the bounded text. † |
| `nlen` | `isize` | Length in bytes of the searched-for sequence. † |

**LMX result type:** `@char`.

```c
STC_INLINE char * c_strnstrn ( const char * str , isize slen , const char * needle , isize nlen )
```

**Native result:** `STC_INLINE char *`.

**Call shape [`c_strnstrn`](../seq.lm2#L6311):**

```lm2
seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [common.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-296)

Source: [common.h:296](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L296)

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

**Call shape [`cbits_clone`](../seq.lm2#L5829):**

```lm2
seq\stc\cbits_clone(input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-169)

Source: [cbits.h:169](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_1ae857ae22428f05"></a>
## `cbits_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `other` | `@const_cbits` | Source bit array whose contents are copied. † |

**LMX result type:** `@cbits`.

```c
STC_INLINE cbits * cbits_copy ( cbits * self , const cbits * other )
```

**Native result:** `STC_INLINE cbits *`.

**Call shape [`cbits_copy`](../seq.lm2#L6602):**

```lm2
seq\stc\cbits_copy(input_self input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-175)

Source: [cbits.h:175](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L175)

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

**Call shape [`cbits_drop`](../seq.lm2#L7095):**

```lm2
seq\stc\cbits_drop(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-158)

Source: [cbits.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L158)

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

**Call shape [`cbits_move`](../seq.lm2#L7087):**

```lm2
seq\stc\cbits_move(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-203)

Source: [cbits.h:203](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L203)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_689b62b5f0aafd67"></a>
## `cbits_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `size` | `const_isize` | Logical number of bits in the resulting bit array. † |
| `value` | `const_native_bool` | Initial value assigned to newly created bits. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool cbits_resize ( cbits * self , const isize size , const bool value )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`cbits_resize`](../seq.lm2#L6568):**

```lm2
seq\stc\cbits_resize(input_self input_size input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-184)

Source: [cbits.h:184](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L184)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_fdef4e120a886653"></a>
## `cbits_set_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `value` | `const_native_bool` | Boolean value written to every bit in the array. † |

```c
STC_INLINE void cbits_set_all ( cbits * self , const bool value )
```

**Native result:** `STC_INLINE void`.

**Call shape [`cbits_set_all`](../seq.lm2#L6579):**

```lm2
seq\stc\cbits_set_all(input_self input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-251)

Source: [cbits.h:200](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L200)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_15f6c44e5086d162"></a>
## `cbits_set_pattern`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |
| `pattern` | `const_uintptr_t` | Machine-word bit pattern repeated across the bit-array storage. † |

```c
STC_INLINE void cbits_set_pattern ( cbits * self , const uintptr_t pattern )
```

**Native result:** `STC_INLINE void`.

**Call shape [`cbits_set_pattern`](../seq.lm2#L6590):**

```lm2
seq\stc\cbits_set_pattern(input_self input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-254)

Source: [cbits.h:201](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_19dd638b323e7de6"></a>
## `cbits_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_cbits` | Dynamic bit-array state containing its allocated words and logical bit count. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize cbits_size ( const cbits * self )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`cbits_size`](../seq.lm2#L7137):**

```lm2
seq\stc\cbits_size(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-159)

Source: [cbits.h:159](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L159)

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

**Call shape [`cbits_take`](../seq.lm2#L6554):**

```lm2
seq\stc\cbits_take(input_self input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-161)

Source: [cbits.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_35d64d94bfc95728"></a>
## `cbits_with_pattern`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `const_isize` | Logical number of bits in the resulting bit array. † |
| `pattern` | `const_uintptr_t` | Machine-word bit pattern repeated across the bit-array storage. † |

**LMX result type:** `cbits`.

```c
STC_INLINE cbits cbits_with_pattern ( const isize size , const uintptr_t pattern )
```

**Native result:** `STC_INLINE cbits`.

**Call shape [`cbits_with_pattern`](../seq.lm2#L6350):**

```lm2
seq\stc\cbits_with_pattern(input_size input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-215)

Source: [cbits.h:215](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L215)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_ea60dd8195a9ff88"></a>
## `cbits_with_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `const_isize` | Logical number of bits in the resulting bit array. † |
| `value` | `const_native_bool` | Initial value assigned to newly created bits. † |

**LMX result type:** `cbits`.

```c
STC_INLINE cbits cbits_with_size ( const isize size , const bool value )
```

**Native result:** `STC_INLINE cbits`.

**Call shape [`cbits_with_size`](../seq.lm2#L6338):**

```lm2
seq\stc\cbits_with_size(input_size input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbits.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-209)

Source: [cbits.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L209)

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

**Call shape [`cco_make_timer_sec`](../seq.lm2#L6167):**

```lm2
seq\stc\cco_make_timer_sec(input_sec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-405)

Source: [coroutine.h:405](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L405)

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

**Call shape [`cco_restart_timer`](../seq.lm2#L7127):**

```lm2
seq\stc\cco_restart_timer(input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-415)

Source: [coroutine.h:415](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L415)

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

**Call shape [`cco_sleep_sec`](../seq.lm2#L6175):**

```lm2
seq\stc\cco_sleep_sec(input_sec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [coroutine.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-384) · [coroutine.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-395)

Source: [coroutine.h:384](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L384)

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

**Call shape [`cco_start_timer_sec`](../seq.lm2#L6613):**

```lm2
seq\stc\cco_start_timer_sec(input_tm input_sec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-410)

Source: [coroutine.h:410](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L410)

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

**Call shape [`cco_taskrunner`](../seq.lm2#L7346):**

```lm2
seq\stc\cco_taskrunner(input_co)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-258)

Source: [coroutine.h:241](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L241)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_5dce750745df44fd"></a>
## `cco_time`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
static inline double cco_time ( void )
```

64-bit value representing 1/10th usecs since Jan 1 1601, 00:00 UTC

**Native result:** `double`.

**Call shape [`cco_time`](../seq.lm2#L7051):**

```lm2
seq\stc\cco_time()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header — source variants:** [coroutine.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-378) · [coroutine.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-389)

Source: [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378)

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

**Call shape [`cco_timer_elapsed_sec`](../seq.lm2#L7105):**

```lm2
seq\stc\cco_timer_elapsed_sec(input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-423)

Source: [coroutine.h:423](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L423)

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

**Call shape [`cco_timer_expired`](../seq.lm2#L7119):**

```lm2
seq\stc\cco_timer_expired(input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-419)

Source: [coroutine.h:419](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L419)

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

**Call shape [`cco_timer_remaining_sec`](../seq.lm2#L7110):**

```lm2
seq\stc\cco_timer_remaining_sec(input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coroutine.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-427)

Source: [coroutine.h:427](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L427)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_e923c076bc8143ea"></a>
## `coption_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opt` | `@coption` | output; must be initialized to coption_init() on first call |
| `argc` | `int` | Number of command-line entries in argv. † |
| `argv` | `char_ptr_array_parameter` | Command-line argument strings scanned for options. † |
| `shortopts` | `const_char_ptr` | Short-option specification, including markers for required or optional option values. † |
| `longopts` | `@const_coption_long` | Long-option descriptor array containing names, value requirements and returned option codes. † |

**LMX result type:** `int`.

```c
static int coption_get ( coption * opt , int argc , char * argv [ ] , const char * shortopts , const coption_long * longopts )
```

**Result:** ASCII val for a short option; longopt.val for a long option;
-1 if argv[] is fully processed; '?' for an unknown option or
an ambiguous long option; ':' if an option argument is missing

**Call shape [`coption_get`](../seq.lm2#L6740):**

```lm2
seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coption.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-108)

Source: [coption.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L103) · [coption.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L108)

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

**Call shape [`coption_init`](../seq.lm2#L7042):**

```lm2
seq\stc\coption_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [coption.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-89)

Source: [coption.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_f805820a4f496ba2"></a>
## `coption_permute_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `char_ptr_array_parameter` | In/out argument-pointer array in which one entry is moved left while intervening entries shift right. † |
| `j` | `int` | Index of the argument entry moved to the left. † |
| `n` | `int` | Number of positions by which argv[j] is moved to the left. † |

```c
static void coption_permute_ ( char * argv [ ] , int j , int n )
```

move argv[j] over n elements to the left

**Native result:** `void`.

**Call shape [`coption_permute_`](../seq.lm2#L6234):**

```lm2
seq\stc\coption_permute_(input_argv input_j input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [coption.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-95)

Source: [coption.h:94](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L94) · [coption.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L95)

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

**Call shape [`crand32_from`](../seq.lm2#L7394):**

```lm2
seq\stc\crand32_from(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-185)

Source: [random.h:185](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L185)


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

**Call shape [`crand32_make_uniform`](../seq.lm2#L6187):**

```lm2
seq\stc\crand32_make_uniform(input_low input_high)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-202)

Source: [random.h:202](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L202)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_make_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L202)


<a id="method-capi_69c44d1a57682945"></a>
## `crand32_real`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
STC_INLINE double crand32_real ( void )
```

**Native result:** `STC_INLINE double`.

**Call shape [`crand32_real`](../seq.lm2#L7056):**

```lm2
seq\stc\crand32_real()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [random.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-191)

Source: [random.h:191](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L191)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_real](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L191)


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

**Call shape [`crand32_real_r`](../seq.lm2#L6762):**

```lm2
seq\stc\crand32_real_r(input_rng input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-174)

Source: [random.h:174](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_real_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L174)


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

**Call shape [`crand32_seed`](../seq.lm2#L7402):**

```lm2
seq\stc\crand32_seed(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-182)

Source: [random.h:182](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_seed](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L182)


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

**Call shape [`crand32_seed_r`](../seq.lm2#L6751):**

```lm2
seq\stc\crand32_seed_r(input_rng input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-156)

Source: [random.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_seed_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L156)


<a id="method-capi_dada9cb43f6a0463"></a>
## `crand32_uint`

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
STC_INLINE uint32_t crand32_uint ( void )
```

**Native result:** `STC_INLINE uint32_t`.

**Call shape [`crand32_uint`](../seq.lm2#L7069):**

```lm2
seq\stc\crand32_uint()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [random.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-188)

Source: [random.h:188](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L188)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uint](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L188)


<a id="method-capi_077602592beeda33"></a>
## `crand32_uint_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand32` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint32_t` | Sequence selector distinguishing independent random-generator streams. † |

**LMX result type:** `uint32_t`.

```c
STC_INLINE uint32_t crand32_uint_r ( crand32 * rng , uint32_t stream )
```

Minimum period length 2^32 per stream. 2^31 streams (odd numbers only)

**Native result:** `STC_INLINE uint32_t`.

**Call shape [`crand32_uint_r`](../seq.lm2#L6774):**

```lm2
seq\stc\crand32_uint_r(input_rng input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-165)

Source: [random.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L164) · [random.h:165](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uint_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L165)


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

**Call shape [`crand32_uniform`](../seq.lm2#L7278):**

```lm2
seq\stc\crand32_uniform(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-217)

Source: [random.h:217](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L217)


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

**Call shape [`crand32_uniform_r`](../seq.lm2#L6788):**

```lm2
seq\stc\crand32_uniform_r(input_rng input_stream input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-209)

Source: [random.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand32_uniform_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L209)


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

**Call shape [`crand64_from`](../seq.lm2#L7412):**

```lm2
seq\stc\crand64_from(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-102)

Source: [random.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L102)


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

**Call shape [`crand64_make_uniform`](../seq.lm2#L6199):**

```lm2
seq\stc\crand64_make_uniform(input_low input_high)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-119)

Source: [random.h:119](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L119)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_make_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L119)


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

**Call shape [`crand64_normal`](../seq.lm2#L7288):**

```lm2
seq\stc\crand64_normal(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-246)

Source: [random.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L43)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_normal](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L43)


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

**Call shape [`crand64_normal_r`](../seq.lm2#L6836):**

```lm2
seq\stc\crand64_normal_r(input_rng input_stream input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-230)

Source: [random.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_normal_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L44)


<a id="method-capi_7aff763c7397aa02"></a>
## `crand64_real`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
STC_INLINE double crand64_real ( void )
```

**Native result:** `STC_INLINE double`.

**Call shape [`crand64_real`](../seq.lm2#L7061):**

```lm2
seq\stc\crand64_real()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [random.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-108)

Source: [random.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_real](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L108)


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

**Call shape [`crand64_real_r`](../seq.lm2#L6810):**

```lm2
seq\stc\crand64_real_r(input_rng input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-91)

Source: [random.h:91](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_real_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L91)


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

**Call shape [`crand64_seed`](../seq.lm2#L7420):**

```lm2
seq\stc\crand64_seed(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-99)

Source: [random.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L99)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_seed](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L99)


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

**Call shape [`crand64_seed_r`](../seq.lm2#L6799):**

```lm2
seq\stc\crand64_seed_r(input_rng input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-73)

Source: [random.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_seed_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L73)


<a id="method-capi_705e426e5cdd70df"></a>
## `crand64_uint`

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
STC_INLINE uint64_t crand64_uint ( void )
```

**Native result:** `STC_INLINE uint64_t`.

**Call shape [`crand64_uint`](../seq.lm2#L7077):**

```lm2
seq\stc\crand64_uint()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [random.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-105)

Source: [random.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uint](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L105)


<a id="method-capi_0453ddda334a88dd"></a>
## `crand64_uint_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@crand64` | Mutable random-generator state advanced when values are drawn. † |
| `stream` | `uint64_t` | Sequence selector distinguishing independent random-generator streams. † |

**LMX result type:** `uint64_t`.

```c
STC_INLINE uint64_t crand64_uint_r ( crand64 * rng , uint64_t stream )
```

Minimum period length 2^64 per stream. 2^63 streams (odd numbers only)

**Native result:** `STC_INLINE uint64_t`.

**Call shape [`crand64_uint_r`](../seq.lm2#L6822):**

```lm2
seq\stc\crand64_uint_r(input_rng input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-82)

Source: [random.h:81](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L81) · [random.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uint_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L82)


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

**Call shape [`crand64_uniform`](../seq.lm2#L7298):**

```lm2
seq\stc\crand64_uniform(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-149)

Source: [random.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uniform](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L149)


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

**Call shape [`crand64_uniform_r`](../seq.lm2#L6850):**

```lm2
seq\stc\crand64_uniform_r(input_rng input_stream input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [random.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=en#line-139)

Source: [random.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: crand64_uniform_r](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L139)


<a id="method-capi_db858b3d4647e394"></a>
## `cregex_captures`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |

**LMX result type:** `int`.

```c
int cregex_captures ( const cregex * re )
```

number of capture groups in a regex pattern, excluding the full match capture (0)

**Native result:** `int`.

**Call shape [`cregex_captures`](../seq.lm2#L7148):**

```lm2
seq\stc\cregex_captures(input_re)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1283)

Source: [cregex.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L108) · [cregex.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_3ec8f060c162d032"></a>
## `cregex_compile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_compile ( cregex * re , const char * pattern )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_compile`](../seq.lm2#L6862):**

```lm2
seq\stc\cregex_compile(input_re input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-95)

Source: [cregex.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L95)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_d90cde3232737fe3"></a>
## `cregex_compile_pro`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |
| `cflags` | `int` | Pattern-compilation flags such as case-insensitive or dot-matches-newline behaviour. † |

**LMX result type:** `int`.

```c
int cregex_compile_pro ( cregex * re , const char * pattern , int cflags )
```

compile a regex from a pattern. return CREG_OK, or negative error code on failure.

---------------------------------------------------------------
API functions

**Native result:** `int`.

**Call shape [`cregex_compile_pro`](../seq.lm2#L6877):**

```lm2
seq\stc\cregex_compile_pro(input_re input_pattern input_cflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1276)

Source: [cregex_prv.c:1271](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/priv/cregex_prv.c#L1271) · [cregex.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L92) · [cregex.h:93](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_2b33d15869e33f3d"></a>
## `cregex_drop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |

```c
void cregex_drop ( cregex * re )
```

destroy regex

**Native result:** `void`.

**Call shape [`cregex_drop`](../seq.lm2#L7308):**

```lm2
seq\stc\cregex_drop(input_re)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1340)

Source: [cregex.h:162](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L162) · [cregex.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L163)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_fe2b003e6a69ce59"></a>
## `cregex_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |

**LMX result type:** `cregex`.

```c
STC_INLINE cregex cregex_from ( const char * pattern )
```

**Native result:** `STC_INLINE cregex`.

**Call shape [`cregex_from`](../seq.lm2#L5872):**

```lm2
seq\stc\cregex_from(input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-104)

Source: [cregex.h:104](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_a445887439b85bbc"></a>
## `cregex_is_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool cregex_is_match ( const cregex * re , const char * input )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`cregex_is_match`](../seq.lm2#L6625):**

```lm2
seq\stc\cregex_is_match(input_re input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-123)

Source: [cregex.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L123)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_3b5387cc6267165d"></a>
## `cregex_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |
| `cflags` | `int` | Pattern-compilation flags such as case-insensitive or dot-matches-newline behaviour. † |

**LMX result type:** `cregex`.

```c
STC_INLINE cregex cregex_make ( const char * pattern , int cflags )
```

construct and return a regex from a pattern. return CREG_OK, or negative error code on failure.

**Native result:** `STC_INLINE cregex`.

**Call shape [`cregex_make`](../seq.lm2#L6283):**

```lm2
seq\stc\cregex_make(input_pattern input_cflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-99)

Source: [cregex.h:98](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L98) · [cregex.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L99)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_dd4c6120768043c4"></a>
## `cregex_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `csview_array` | Output string-view array for the whole match and captured groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match ( const cregex * re , const char * input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match`](../seq.lm2#L6654):**

```lm2
seq\stc\cregex_match(input_re input_input input_match)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-120)

Source: [cregex.h:120](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_9a4e35cc19ed9451"></a>
## `cregex_match_aio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `csview_array` | Output string-view array for the whole match and captured groups. † |

**LMX result type:** `int`.

```c
int cregex_match_aio ( const char * pattern , const char * input , csview match [ ] )
```

match + compile RE pattern

**Native result:** `int`.

**Call shape [`cregex_match_aio`](../seq.lm2#L6249):**

```lm2
seq\stc\cregex_match_aio(input_pattern input_input input_match)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1298)

Source: [cregex.h:138](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L138) · [cregex.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_e29bd49cbf965bf6"></a>
## `cregex_match_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `csview_array` | In/out match views retaining the previous match and receiving the next match and capture groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match_next ( const cregex * re , const char * input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match_next`](../seq.lm2#L6661):**

```lm2
seq\stc\cregex_match_next(input_re input_input input_match)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-134)

Source: [cregex.h:134](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L134)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_c712bd4a776fdb20"></a>
## `cregex_match_next_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `csview_array` | In/out match views retaining the previous match and receiving the next match and capture groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match_next_sv ( const cregex * re , csview input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match_next_sv`](../seq.lm2#L6713):**

```lm2
seq\stc\cregex_match_next_sv(input_re input_input input_match)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-126)

Source: [cregex.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_30b65a9b776c12cd"></a>
## `cregex_match_pro`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `csview_array` | Output string-view array for the whole match and captured groups. † |
| `mflags` | `int` | Match-search flags controlling how the compiled expression is applied. † |

**LMX result type:** `int`.

```c
int cregex_match_pro ( const cregex * re , const char * input , csview match [ ] , int mflags )
```

return CREG_OK, CREG_NOMATCH or CREG_MATCHERROR.

**Native result:** `int`.

**Call shape [`cregex_match_pro`](../seq.lm2#L6678):**

```lm2
seq\stc\cregex_match_pro(input_re input_input input_match input_mflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1288)

Source: [cregex.h:112](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L112) · [cregex.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_6f699756a2a890e5"></a>
## `cregex_match_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `match` | `csview_array` | Output string-view array for the whole match and captured groups. † |

**LMX result type:** `int`.

```c
STC_INLINE int cregex_match_sv ( const cregex * re , csview input , csview match [ ] )
```

**Native result:** `STC_INLINE int`.

**Call shape [`cregex_match_sv`](../seq.lm2#L6720):**

```lm2
seq\stc\cregex_match_sv(input_re input_input input_match)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-115)

Source: [cregex.h:115](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L115)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_cfab0a381cc59115"></a>
## `cregex_replace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const_char_ptr` | Replacement template inserted for a match, including supported capture references. † |

**LMX result type:** `cstr`.

```c
STC_INLINE cstr cregex_replace ( const cregex * re , const char * input , const char * replace )
```

replace const char* input with replace using regular expression pattern

**Native result:** `STC_INLINE cstr`.

**Call shape [`cregex_replace`](../seq.lm2#L6640):**

```lm2
seq\stc\cregex_replace(input_re input_input input_replace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-147)

Source: [cregex.h:146](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L146) · [cregex.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_47e226c366e5bcec"></a>
## `cregex_replace_aio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |
| `input` | `const_char_ptr` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const_char_ptr` | Replacement template inserted for a match, including supported capture references. † |

**LMX result type:** `cstr`.

```c
STC_INLINE cstr cregex_replace_aio ( const char * pattern , const char * input , const char * replace )
```

**Native result:** `STC_INLINE cstr`.

**Call shape [`cregex_replace_aio`](../seq.lm2#L5863):**

```lm2
seq\stc\cregex_replace_aio(input_pattern input_input input_replace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cregex.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=en#line-157)

Source: [cregex.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L157)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_8713da8435ae9b33"></a>
## `cregex_replace_aio_pro`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | Regular-expression text to compile for matching or replacement. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const_char_ptr` | Replacement template inserted for a match, including supported capture references. † |
| `count` | `int` | Maximum number of matches to replace. † |
| `transform` | `cregex_replace_aio_pro_transform_callback` | Optional callback converting a captured group into replacement text in the supplied result string. † |
| `crflags` | `int` | Combined pattern-compilation and replacement option flags. † |

**LMX result type:** `cstr`.

```c
cstr cregex_replace_aio_pro ( const char * pattern , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int crflags )
```

replace + compile RE pattern, and extra arguments

**Native result:** `cstr`.

**Call shape [`cregex_replace_aio_pro`](../seq.lm2#L6270):**

```lm2
seq\stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1329)

Source: [cregex.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L153) · [cregex.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_9bc40a34a2ded929"></a>
## `cregex_replace_pro`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `re` | `@const_cregex` | Regular-expression object containing the compiled pattern and capture-group metadata. † |
| `input` | `csview` | Text or bounded string view searched for regular-expression matches. † |
| `replace` | `const_char_ptr` | Replacement template inserted for a match, including supported capture references. † |
| `count` | `int` | Maximum number of matches to replace. † |
| `transform` | `cregex_replace_pro_transform_callback` | Optional callback converting a captured group into replacement text in the supplied result string. † |
| `rflags` | `int` | Replacement flags controlling match iteration and output construction. † |

**LMX result type:** `cstr`.

```c
cstr cregex_replace_pro ( const cregex * re , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int rflags )
```

replace csview input with replace using regular expression pattern

**Native result:** `cstr`.

**Call shape [`cregex_replace_pro`](../seq.lm2#L6699):**

```lm2
seq\stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cregex_prv.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=en#line-1307)

Source: [cregex.h:142](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L142) · [cregex.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)


<a id="method-capi_d73ba06d5a316230"></a>
## `csview_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `csview_iter` | UTF-8 iterator retaining the current character view and end position. † |
| `u8pos` | `isize` | Signed number of Unicode code points by which to advance the iterator. † |

**LMX result type:** `csview_iter`.

```c
csview_iter csview_advance ( csview_iter it , isize u8pos )
```

csview is a non-zero-terminated string view.

**Native result:** `csview_iter`.

**Call shape [`csview_advance`](../seq.lm2#L6542):**

```lm2
seq\stc\csview_advance(input_it input_u8pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-183)

Source: [csview.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L23) · [csview.h:36](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L36)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_advance](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L36)


<a id="method-capi_3d136fae3eabdd3e"></a>
## `csview_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `csview_iter`.

```c
STC_INLINE csview_iter csview_begin ( const csview * self )
```

utf8 iterator

**Native result:** `STC_INLINE csview_iter`.

**Call shape [`csview_begin`](../seq.lm2#L7159):**

```lm2
seq\stc\csview_begin(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-109)

Source: [csview.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L108) · [csview.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_begin](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L109)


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

**Call shape [`csview_clear`](../seq.lm2#L7317):**

```lm2
seq\stc\csview_clear(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-48)

Source: [csview.h:48](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L48)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_clear](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L48)


<a id="method-capi_4b3d9d7666f1931d"></a>
## `csview_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_csview` | One of the two borrowed string views being compared. † |
| `y` | `@const_csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int csview_cmp ( const csview * x , const csview * y )
```

---- Container helper functions ----

**Native result:** `STC_INLINE int`.

**Call shape [`csview_cmp`](../seq.lm2#L7185):**

```lm2
seq\stc\csview_cmp(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-143)

Source: [csview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L141) · [csview.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_cmp](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L143)


<a id="method-capi_d3f2372a5a2fcf13"></a>
## `csview_contains`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_contains ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_contains`](../seq.lm2#L6392):**

```lm2
seq\stc\csview_contains(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-69)

Source: [csview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_contains](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L69)


<a id="method-capi_5d64417bf3d54354"></a>
## `csview_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `csview_iter`.

```c
STC_INLINE csview_iter csview_end ( const csview * self )
```

**Native result:** `STC_INLINE csview_iter`.

**Call shape [`csview_end`](../seq.lm2#L7164):**

```lm2
seq\stc\csview_end(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-114)

Source: [csview.h:114](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L114)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_end](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L114)


<a id="method-capi_ff9bba2b0e0578f8"></a>
## `csview_ends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_ends_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_ends_with`](../seq.lm2#L6398):**

```lm2
seq\stc\csview_ends_with(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-77)

Source: [csview.h:77](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_ends_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L77)


<a id="method-capi_15ed5985ac226be1"></a>
## `csview_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_csview` | One of the two borrowed string views being compared. † |
| `y` | `@const_csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_eq ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_eq`](../seq.lm2#L7202):**

```lm2
seq\stc\csview_eq(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-149)

Source: [csview.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_eq](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L149)


<a id="method-capi_04ddced93b6bd8e3"></a>
## `csview_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_equals ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_equals`](../seq.lm2#L6404):**

```lm2
seq\stc\csview_equals(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-55)

Source: [csview.h:55](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_equals](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L55)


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

**Call shape [`csview_equals_sv`](../seq.lm2#L6091):**

```lm2
seq\stc\csview_equals_sv(input_sv1 input_sv2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-52)

Source: [csview.h:52](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_equals_sv](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L52)


<a id="method-capi_20db4cab7d6d259c"></a>
## `csview_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize csview_find ( csview sv , const char * str )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`csview_find`](../seq.lm2#L6381):**

```lm2
seq\stc\csview_find(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-66)

Source: [csview.h:66](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_find](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L66)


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

**Call shape [`csview_find_sv`](../seq.lm2#L6109):**

```lm2
seq\stc\csview_find_sv(input_sv input_search)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-61)

Source: [csview.h:61](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L61)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_find_sv](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L61)


<a id="method-capi_5d176f98dd5ad980"></a>
## `csview_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_from ( const char * str )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_from`](../seq.lm2#L5881):**

```lm2
seq\stc\csview_from(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-43)

Source: [csview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L43)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L43)


<a id="method-capi_9ca189933ffa8260"></a>
## `csview_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_csview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t csview_hash ( const csview * self )
```

**Native result:** `STC_INLINE size_t`.

**Call shape [`csview_hash`](../seq.lm2#L7173):**

```lm2
seq\stc\csview_hash(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-58)

Source: [csview.h:58](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L58)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_hash](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L58)


<a id="method-capi_fa601d4c0760af48"></a>
## `csview_icmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_csview` | One of the two borrowed string views being compared. † |
| `y` | `@const_csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int csview_icmp ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`csview_icmp`](../seq.lm2#L7191):**

```lm2
seq\stc\csview_icmp(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-163)

Source: [csview.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L163)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_icmp](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L163)


<a id="method-capi_cc02524c840fca3a"></a>
## `csview_iends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_iends_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_iends_with`](../seq.lm2#L6410):**

```lm2
seq\stc\csview_iends_with(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-171)

Source: [csview.h:171](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L171)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_iends_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L171)


<a id="method-capi_d9b68960329e4183"></a>
## `csview_ieq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_csview` | One of the two borrowed string views being compared. † |
| `y` | `@const_csview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_ieq ( const csview * x , const csview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_ieq`](../seq.lm2#L7208):**

```lm2
seq\stc\csview_ieq(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-160)

Source: [csview.h:160](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_ieq](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L160)


<a id="method-capi_0c8577a3577edfec"></a>
## `csview_iequals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_iequals ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_iequals`](../seq.lm2#L6416):**

```lm2
seq\stc\csview_iequals(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-157)

Source: [csview.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L157)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_iequals](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L157)


<a id="method-capi_3f771b71a4b7c883"></a>
## `csview_iequals_sv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv1` | `csview` | One of the two string views checked for equality. † |
| `sv2` | `csview` | One of the two string views checked for equality. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_iequals_sv ( csview sv1 , csview sv2 )
```

---- case insensitive ----

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_iequals_sv`](../seq.lm2#L6098):**

```lm2
seq\stc\csview_iequals_sv(input_sv1 input_sv2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-154)

Source: [csview.h:152](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L152) · [csview.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_iequals_sv](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L154)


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

**Call shape [`csview_is_empty`](../seq.lm2#L6132):**

```lm2
seq\stc\csview_is_empty(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-50)

Source: [csview.h:50](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L50)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_is_empty](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L50)


<a id="method-capi_657acf5241be31c7"></a>
## `csview_istarts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_istarts_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_istarts_with`](../seq.lm2#L6422):**

```lm2
seq\stc\csview_istarts_with(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-166)

Source: [csview.h:166](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_istarts_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L166)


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

**Call shape [`csview_next`](../seq.lm2#L7326):**

```lm2
seq\stc\csview_next(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-117)

Source: [csview.h:117](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_next](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L117)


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

**Call shape [`csview_size`](../seq.lm2#L6118):**

```lm2
seq\stc\csview_size(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-49)

Source: [csview.h:49](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L49)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_size](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L49)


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

**Call shape [`csview_slice`](../seq.lm2#L6490):**

```lm2
seq\stc\csview_slice(input_sv input_p1 input_p2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-89)

Source: [csview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_slice](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L89)


<a id="method-capi_275877dc7eb8208f"></a>
## `csview_starts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool csview_starts_with ( csview sv , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`csview_starts_with`](../seq.lm2#L6428):**

```lm2
seq\stc\csview_starts_with(input_sv input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-72)

Source: [csview.h:72](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L72)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_starts_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L72)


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

**Call shape [`csview_subview`](../seq.lm2#L6503):**

```lm2
seq\stc\csview_subview(input_sv input_pos input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-82)

Source: [csview.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_subview](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L82)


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

**Call shape [`csview_subview_pro`](../seq.lm2#L6516):**

```lm2
seq\stc\csview_subview_pro(input_sv input_pos input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-193)

Source: [csview.h:37](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L37)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_subview_pro](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L37)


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

**Call shape [`csview_tail`](../seq.lm2#L6454):**

```lm2
seq\stc\csview_tail(input_sv input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-105)

Source: [csview.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_tail](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L105)


<a id="method-capi_5fce2c51790b68de"></a>
## `csview_token`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `csview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `sep` | `const_char_ptr` | Text separator delimiting successive tokens. † |
| `pos` | `@isize` | In/out byte offset indicating where the next token scan begins. † |

**LMX result type:** `csview`.

```c
csview csview_token ( csview sv , const char * sep , isize * pos )
```

**Native result:** `csview`.

**Call shape [`csview_token`](../seq.lm2#L6442):**

```lm2
seq\stc\csview_token(input_sv input_sep input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-204)

Source: [csview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_token](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L38)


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

**Call shape [`csview_trim`](../seq.lm2#L6070):**

```lm2
seq\stc\csview_trim(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-102)

Source: [csview.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_trim](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L102)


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

**Call shape [`csview_trim_end`](../seq.lm2#L6075):**

```lm2
seq\stc\csview_trim_end(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-99)

Source: [csview.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L99)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_trim_end](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L99)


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

**Call shape [`csview_trim_start`](../seq.lm2#L6080):**

```lm2
seq\stc\csview_trim_start(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-96)

Source: [csview.h:96](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L96)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_trim_start](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L96)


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

**Call shape [`csview_u8_at`](../seq.lm2#L6476):**

```lm2
seq\stc\csview_u8_at(input_sv input_u8pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-231)

Source: [csview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L41)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_u8_at](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L41)


<a id="method-capi_745660c36cb4cebd"></a>
## `csview_u8_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |
| `u8len` | `isize` | Number of Unicode code points to include in the resulting view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_u8_from ( const char * str , isize u8pos , isize u8len )
```

utf8

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_u8_from`](../seq.lm2#L6326):**

```lm2
seq\stc\csview_u8_from(input_str input_u8pos input_u8len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-124)

Source: [csview.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L123) · [csview.h:124](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L124)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_u8_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L124)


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

**Call shape [`csview_u8_size`](../seq.lm2#L6123):**

```lm2
seq\stc\csview_u8_size(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-127)

Source: [csview.h:127](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_u8_size](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L127)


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

**Call shape [`csview_u8_subview`](../seq.lm2#L6529):**

```lm2
seq\stc\csview_u8_subview(input_sv input_u8pos input_u8len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-213)

Source: [csview.h:39](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L39)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_u8_subview](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L39)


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

**Call shape [`csview_u8_tail`](../seq.lm2#L6465):**

```lm2
seq\stc\csview_u8_tail(input_sv input_u8len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-223)

Source: [csview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L40)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_u8_tail](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L40)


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

**Call shape [`csview_u8_valid`](../seq.lm2#L6137):**

```lm2
seq\stc\csview_u8_valid(input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-130)

Source: [csview.h:130](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_u8_valid](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L130)


<a id="method-capi_3e2d0ff770cd8847"></a>
## `csview_with_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `n` | `isize` | Length in bytes of the requested text view. † |

**LMX result type:** `csview`.

```c
STC_INLINE csview csview_with_n ( const char * str , isize n )
```

**Native result:** `STC_INLINE csview`.

**Call shape [`csview_with_n`](../seq.lm2#L6295):**

```lm2
seq\stc\csview_with_n(input_str input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [csview.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=en#line-45)

Source: [csview.h:45](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: csview_with_n](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L45)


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

**Call shape [`zsview_advance`](../seq.lm2#L7033):**

```lm2
seq\stc\zsview_advance(input_it input_u8pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-132)

Source: [zsview.h:132](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L132)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_advance](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L132)


<a id="method-capi_4bc26f6ed19700b1"></a>
## `zsview_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_begin ( const zsview * self )
```

utf8 iterator

**Native result:** `STC_INLINE zsview_iter`.

**Call shape [`zsview_begin`](../seq.lm2#L7229):**

```lm2
seq\stc\zsview_begin(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-118)

Source: [zsview.h:116](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L116) · [zsview.h:118](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_begin](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L118)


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

**Call shape [`zsview_clear`](../seq.lm2#L7355):**

```lm2
seq\stc\zsview_clear(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-40)

Source: [zsview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L40)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_clear](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L40)


<a id="method-capi_313a8960ccc33efe"></a>
## `zsview_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_zsview` | One of the two borrowed string views being compared. † |
| `y` | `@const_zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int zsview_cmp ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`zsview_cmp`](../seq.lm2#L7245):**

```lm2
seq\stc\zsview_cmp(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-144)

Source: [zsview.h:144](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L144)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_cmp](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L144)


<a id="method-capi_ddef91d1870be468"></a>
## `zsview_contains`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_contains ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_contains`](../seq.lm2#L6900):**

```lm2
seq\stc\zsview_contains(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-56)

Source: [zsview.h:56](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_contains](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L56)


<a id="method-capi_189a69e58ea3202f"></a>
## `zsview_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_end ( const zsview * self )
```

**Native result:** `STC_INLINE zsview_iter`.

**Call shape [`zsview_end`](../seq.lm2#L7234):**

```lm2
seq\stc\zsview_end(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-122)

Source: [zsview.h:122](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_end](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L122)


<a id="method-capi_a31a14c088f2437a"></a>
## `zsview_ends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_ends_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_ends_with`](../seq.lm2#L6906):**

```lm2
seq\stc\zsview_ends_with(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-64)

Source: [zsview.h:64](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L64)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_ends_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L64)


<a id="method-capi_de69d05c1d0a0a8b"></a>
## `zsview_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_zsview` | One of the two borrowed string views being compared. † |
| `y` | `@const_zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_eq ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_eq`](../seq.lm2#L7262):**

```lm2
seq\stc\zsview_eq(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-147)

Source: [zsview.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_eq](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L147)


<a id="method-capi_1e8b8d2dc389e58d"></a>
## `zsview_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_equals ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_equals`](../seq.lm2#L6912):**

```lm2
seq\stc\zsview_equals(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-46)

Source: [zsview.h:46](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_equals](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L46)


<a id="method-capi_4c22d142ffd86b50"></a>
## `zsview_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `search` | `const_char_ptr` | Zero-terminated substring to locate within the source view. † |

**LMX result type:** `isize`.

```c
STC_INLINE isize zsview_find ( zsview zs , const char * search )
```

**Native result:** `STC_INLINE isize`.

**Call shape [`zsview_find`](../seq.lm2#L6889):**

```lm2
seq\stc\zsview_find(input_zs input_search)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-51)

Source: [zsview.h:51](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_find](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L51)


<a id="method-capi_3cc4a3f619bb1c22"></a>
## `zsview_from`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_from ( const char * str )
```

zsview is a zero-terminated string view.

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_from`](../seq.lm2#L5900):**

```lm2
seq\stc\zsview_from(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-38)

Source: [zsview.h:24](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L24) · [zsview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_from](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L38)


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

**Call shape [`zsview_from_pos`](../seq.lm2#L6960):**

```lm2
seq\stc\zsview_from_pos(input_zs input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-69)

Source: [zsview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_from_pos](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L69)


<a id="method-capi_1eadc6a5e8253623"></a>
## `zsview_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@const_zsview` | String-view descriptor containing a borrowed character pointer and byte length. † |

**LMX result type:** `size_t`.

```c
STC_INLINE size_t zsview_hash ( const zsview * self )
```

---- Container helper functions ----

**Native result:** `STC_INLINE size_t`.

**Call shape [`zsview_hash`](../seq.lm2#L7219):**

```lm2
seq\stc\zsview_hash(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-141)

Source: [zsview.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L139) · [zsview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_hash](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L141)


<a id="method-capi_7dd94195be578dd7"></a>
## `zsview_icmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_zsview` | One of the two borrowed string views being compared. † |
| `y` | `@const_zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `int`.

```c
STC_INLINE int zsview_icmp ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE int`.

**Call shape [`zsview_icmp`](../seq.lm2#L7251):**

```lm2
seq\stc\zsview_icmp(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-150)

Source: [zsview.h:150](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_icmp](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L150)


<a id="method-capi_a18c1cc8219d39cc"></a>
## `zsview_iends_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_iends_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_iends_with`](../seq.lm2#L6918):**

```lm2
seq\stc\zsview_iends_with(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-164)

Source: [zsview.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_iends_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L164)


<a id="method-capi_42b2fbbd775bb905"></a>
## `zsview_ieq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@const_zsview` | One of the two borrowed string views being compared. † |
| `y` | `@const_zsview` | One of the two borrowed string views being compared. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_ieq ( const zsview * x , const zsview * y )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_ieq`](../seq.lm2#L7268):**

```lm2
seq\stc\zsview_ieq(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-153)

Source: [zsview.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L153)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_ieq](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L153)


<a id="method-capi_a1cafb48086e35fb"></a>
## `zsview_iequals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_iequals ( zsview zs , const char * str )
```

---- case insensitive ----

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_iequals`](../seq.lm2#L6925):**

```lm2
seq\stc\zsview_iequals(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-158)

Source: [zsview.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L156) · [zsview.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L158)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_iequals](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L158)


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

**Call shape [`zsview_is_empty`](../seq.lm2#L7484):**

```lm2
seq\stc\zsview_is_empty(input_zs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-44)

Source: [zsview.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_is_empty](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L44)


<a id="method-capi_5e0d76d4cd08a870"></a>
## `zsview_istarts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_istarts_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_istarts_with`](../seq.lm2#L6931):**

```lm2
seq\stc\zsview_istarts_with(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-161)

Source: [zsview.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_istarts_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L161)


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

**Call shape [`zsview_next`](../seq.lm2#L7364):**

```lm2
seq\stc\zsview_next(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-126)

Source: [zsview.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_next](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L126)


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

**Call shape [`zsview_size`](../seq.lm2#L7470):**

```lm2
seq\stc\zsview_size(input_zs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-43)

Source: [zsview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L43)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_size](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L43)


<a id="method-capi_abef0db42d236df5"></a>
## `zsview_starts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
STC_INLINE bool zsview_starts_with ( zsview zs , const char * str )
```

**Native result:** `STC_INLINE bool`.

**Call shape [`zsview_starts_with`](../seq.lm2#L6937):**

```lm2
seq\stc\zsview_starts_with(input_zs input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-59)

Source: [zsview.h:59](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_starts_with](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L59)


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

**Call shape [`zsview_subview`](../seq.lm2#L7008):**

```lm2
seq\stc\zsview_subview(input_zs input_pos input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-74)

Source: [zsview.h:74](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_subview](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L74)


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

**Call shape [`zsview_sv`](../seq.lm2#L7461):**

```lm2
seq\stc\zsview_sv(input_zs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-41)

Source: [zsview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L41)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_sv](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L41)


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

**Call shape [`zsview_tail`](../seq.lm2#L6949):**

```lm2
seq\stc\zsview_tail(input_zs input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-80)

Source: [zsview.h:80](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_tail](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L80)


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

**Call shape [`zsview_u8_at`](../seq.lm2#L6994):**

```lm2
seq\stc\zsview_u8_at(input_zs input_u8pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-103)

Source: [zsview.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_u8_at](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L103)


<a id="method-capi_9a099be311f3148f"></a>
## `zsview_u8_from_pos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zs` | `zsview` | Borrowed text view containing the characters and explicit byte length to inspect or slice. † |
| `u8pos` | `isize` | Starting position counted in Unicode code points. † |

**LMX result type:** `zsview`.

```c
STC_INLINE zsview zsview_u8_from_pos ( zsview zs , isize u8pos )
```

utf8

**Native result:** `STC_INLINE zsview`.

**Call shape [`zsview_u8_from_pos`](../seq.lm2#L6983):**

```lm2
seq\stc\zsview_u8_from_pos(input_zs input_u8pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-89)

Source: [zsview.h:87](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L87) · [zsview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_u8_from_pos](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L89)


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

**Call shape [`zsview_u8_size`](../seq.lm2#L7475):**

```lm2
seq\stc\zsview_u8_size(input_zs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-110)

Source: [zsview.h:110](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_u8_size](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L110)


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

**Call shape [`zsview_u8_subview`](../seq.lm2#L7021):**

```lm2
seq\stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-100)

Source: [zsview.h:100](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_u8_subview](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L100)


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

**Call shape [`zsview_u8_tail`](../seq.lm2#L6971):**

```lm2
seq\stc\zsview_u8_tail(input_zs input_u8len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-92)

Source: [zsview.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L92)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_u8_tail](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L92)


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

**Call shape [`zsview_u8_valid`](../seq.lm2#L7489):**

```lm2
seq\stc\zsview_u8_valid(input_zs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [zsview.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=en#line-113)

Source: [zsview.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc: zsview_u8_valid](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L113)
