# databases:hiredis — method reference

Pinned source version: `v1.5.1`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_cafc2c3b84540eff"></a>
## `c99_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `size` | `size_t` | Capacity of the formatted-output buffer in bytes, including terminator space. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )
```

**Native result:** `int`.

**Call form `c99_snprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [win32.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-38)

Source: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45d67b73f59a1b65"></a>
## `c99_vsnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `size` | `size_t` | Capacity of the formatted-output buffer in bytes, including terminator space. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )
```

**Native result:** `int`.

**Call shape [`c99_vsnprintf`](../db.lm2#L18270):**

```lm2
db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [win32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-26)

Source: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6c985de3d60a1217"></a>
## `dictAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `key` | `@` | Dictionary key to insert, locate, replace or remove. † |
| `val` | `@` | Value to associate with the dictionary key. † |

**LMX result type:** `int`.

```c
static int dictAdd ( dict * ht , void * key , void * val )
```

Add an element to the target hash table

**Native result:** `int`.

**Call shape [`dictAdd`](../db.lm2#L18333):**

```lm2
db\redis\hiredis\dictAdd(input_ht input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-141)

Source: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117) · [dict.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b88b58751d0c0b8d"></a>
## `dictCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `@dictType` | Dictionary operation table defining hashing, key comparison and key/value lifetime handling. † |
| `privDataPtr` | `@` | Application context passed to dictionary operation callbacks. † |

**LMX result type:** `@dict`.

```c
static dict * dictCreate ( dictType * type , void * privDataPtr )
```

Create a new hash table

**Native result:** `dict *`.

**Call shape [`dictCreate`](../db.lm2#L18294):**

```lm2
db\redis\hiredis\dictCreate(input_type input_privDataPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-74)

Source: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115) · [dict.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84f36d21d82a24e4"></a>
## `dictDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `key` | `const_void_ptr` | Dictionary key to insert, locate, replace or remove. † |

**LMX result type:** `int`.

```c
static int dictDelete ( dict * ht , const void * key )
```

Search and remove an element

**Native result:** `int`.

**Call shape [`dictDelete`](../db.lm2#L18307):**

```lm2
db\redis\hiredis\dictDelete(input_ht input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-194)

Source: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119) · [dict.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L193)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eab6179b517c14eb"></a>
## `dictExpand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `size` | `ulong` | Requested hash-table bucket capacity. † |

**LMX result type:** `int`.

```c
static int dictExpand ( dict * ht , unsigned long size )
```

Expand or create the hashtable

**Native result:** `int`.

**Call shape [`dictExpand`](../db.lm2#L18355):**

```lm2
db\redis\hiredis\dictExpand(input_ht input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-92)

Source: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116) · [dict.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44143ce98ef4e967"></a>
## `dictFind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `key` | `const_void_ptr` | Dictionary key to insert, locate, replace or remove. † |

**LMX result type:** `@dictEntry`.

```c
static dictEntry * dictFind ( dict * ht , const void * key )
```

**Native result:** `dictEntry *`.

**Call shape [`dictFind`](../db.lm2#L18318):**

```lm2
db\redis\hiredis\dictFind(input_ht input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-255)

Source: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b61fc4bffd70b419"></a>
## `dictGenHashFunction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_uchar_ptr` | Key bytes whose hash is computed. † |
| `len` | `int` | Number of key bytes included in the hash. † |

**LMX result type:** `uint`.

```c
static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )
```

API

Generic hash function (a popular one from Bernstein).
I tested a few and this was the best.

**Native result:** `unsigned int`.

**Call shape [`dictGenHashFunction`](../db.lm2#L18009):**

```lm2
db\redis\hiredis\dictGenHashFunction(input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-54)

Source: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113) · [dict.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L114) · [dict.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L52) · [dict.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.h#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_8674c7657b82480d"></a>
## `dictInitIterator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@dictIterator` | Hash-table iterator retaining the current bucket and entry position. † |
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |

```c
static void dictInitIterator ( dictIterator * iter , dict * ht )
```

**Native result:** `void`.

**Call shape [`dictInitIterator`](../db.lm2#L18281):**

```lm2
db\redis\hiredis\dictInitIterator(input_iter input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-270)

Source: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1222f651ba47fe69"></a>
## `dictNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@dictIterator` | Hash-table iterator retaining the current bucket and entry position. † |

**LMX result type:** `@dictEntry`.

```c
static dictEntry * dictNext ( dictIterator * iter )
```

**Native result:** `dictEntry *`.

**Call shape [`dictNext`](../db.lm2#L20083):**

```lm2
db\redis\hiredis\dictNext(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-277)

Source: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eec8535436eb8863"></a>
## `dictRelease`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |

```c
static void dictRelease ( dict * ht )
```

Clear & Release the hash table

**Native result:** `void`.

**Call shape [`dictRelease`](../db.lm2#L20073):**

```lm2
db\redis\hiredis\dictRelease(input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-250)

Source: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120) · [dict.c:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L249)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0afef6809a7fa0e"></a>
## `dictReplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `key` | `@` | Dictionary key to insert, locate, replace or remove. † |
| `val` | `@` | Value to associate with the dictionary key. † |

**LMX result type:** `int`.

```c
static int dictReplace ( dict * ht , void * key , void * val )
```

Add an element, discarding the old if the key already exists. Return 1 if the key was added from scratch, 0 if there was already an element with such key and dictReplace() just performed a value update operation.

**Native result:** `int`.

**Call shape [`dictReplace`](../db.lm2#L18342):**

```lm2
db\redis\hiredis\dictReplace(input_ht input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dict.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-169)

Source: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118) · [dict.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/dict.c#L165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c20f64d947d812e6"></a>
## `ffc_from_chars_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const_char_ptr` | First character of the numeric text range to parse. † |
| `end` | `const_char_ptr` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@double` | Receives the parsed numeric value in the requested destination representation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )
```

When included from a FFC_IMPL translation unit, the critical-path API functions are declared always_inline so GCC inlines them at call sites in the same TU. In non-FFC_IMPL TUs the declarations are plain extern.

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_double`](../db.lm2#L17805):**

```lm2
db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254) · [ffc.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L239)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9f6bb8556ee14c00"></a>
## `ffc_from_chars_double_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const_char_ptr` | First character of the numeric text range to parse. † |
| `end` | `const_char_ptr` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@double` | Receives the parsed numeric value in the requested destination representation. † |
| `options` | `ffc_parse_options` | Numeric parsing options selecting permitted formats and conversion behaviour. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_double_options`](../db.lm2#L17821):**

```lm2
db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3252)

Source: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84adb41ef766db8e"></a>
## `ffc_from_chars_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const_char_ptr` | First character of the numeric text range to parse. † |
| `end` | `const_char_ptr` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@float` | Receives the parsed numeric value in the requested destination representation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_float`](../db.lm2#L17849):**

```lm2
db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f85d584416170f96"></a>
## `ffc_from_chars_float_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const_char_ptr` | First character of the numeric text range to parse. † |
| `end` | `const_char_ptr` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@float` | Receives the parsed numeric value in the requested destination representation. † |
| `options` | `ffc_parse_options` | Numeric parsing options selecting permitted formats and conversion behaviour. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_float_options`](../db.lm2#L17865):**

```lm2
db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3278)

Source: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_40b401407505a808"></a>
## `ffc_parse_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `out` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_double ( size_t len , const char * input , double * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_double`](../db.lm2#L19397):**

```lm2
db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3265)

Source: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1d9bc786dd3ccf3f"></a>
## `ffc_parse_double_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `double`.

```c
double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )
```

A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

**Native result:** `double`.

**Call shape [`ffc_parse_double_simple`](../db.lm2#L19413):**

```lm2
db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3269)

Source: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210) · [ffc.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L206)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1f91e9b907ca0bc7"></a>
## `ffc_parse_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `s` | `const_char_ptr` | Source numeric text to parse. † |
| `out` | `@float` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_float ( size_t len , const char * s , float * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_float`](../db.lm2#L19442):**

```lm2
db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3288)

Source: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_51d67e7a15bf968f"></a>
## `ffc_parse_float_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `s` | `const_char_ptr` | Source numeric text to parse. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `float`.

```c
float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )
```

A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

**Native result:** `float`.

**Call shape [`ffc_parse_float_simple`](../db.lm2#L19428):**

```lm2
db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3292)

Source: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261) · [ffc.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L257)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c414a583cbf0fbd3"></a>
## `ffc_parse_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@int32_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_i32`](../db.lm2#L19335):**

```lm2
db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3315)

Source: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_486ca6eb613bbb8b"></a>
## `ffc_parse_i32_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `int32_t`.

```c
int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `int32_t`.

**Call shape [`ffc_parse_i32_simple`](../db.lm2#L19272):**

```lm2
db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3346)

Source: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44a0be4da138442c"></a>
## `ffc_parse_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_i64`](../db.lm2#L19351):**

```lm2
db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3301)

Source: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_155d64650e0de4f0"></a>
## `ffc_parse_i64_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `int64_t`.

```c
int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

A simplified API; the result will be 0 on error, not uninitialized. If outcome is null, it will not be written to

**Native result:** `int64_t`.

**Call shape [`ffc_parse_i64_simple`](../db.lm2#L19289):**

```lm2
db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3330)

Source: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275) · [ffc.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ffc.h#L271)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2ad69eaf16e0f6e6"></a>
## `ffc_parse_json_number`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const_char_ptr` | First character of the numeric text range to parse. † |
| `end` | `const_char_ptr` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@ffc_json_number` | Receives the parsed numeric value in the requested destination representation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_json_number`](../db.lm2#L17835):**

```lm2
db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3363)

Source: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_47c6178c8c2bca40"></a>
## `ffc_parse_options_default`

### Arguments

No arguments.

**LMX result type:** `ffc_parse_options`.

```c
ffc_parse_options ffc_parse_options_default ( void )
```

section: parse

**Native result:** `ffc_parse_options`.

**Call shape [`ffc_parse_options_default`](../db.lm2#L19470):**

```lm2
db\redis\hiredis\ffc_parse_options_default()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [ffc.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-1226)

Source: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d416b928c9cdea1d"></a>
## `ffc_parse_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@uint32_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_u32`](../db.lm2#L19367):**

```lm2
db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3322)

Source: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_184dd47bcb413711"></a>
## `ffc_parse_u32_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `uint32_t`.

```c
uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint32_t`.

**Call shape [`ffc_parse_u32_simple`](../db.lm2#L19304):**

```lm2
db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3354)

Source: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_014edf9043f2ce65"></a>
## `ffc_parse_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@uint64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_u64`](../db.lm2#L19383):**

```lm2
db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3308)

Source: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_88b5858c0731f8fc"></a>
## `ffc_parse_u64_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `uint64_t`.

```c
uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint64_t`.

**Call shape [`ffc_parse_u64_simple`](../db.lm2#L19319):**

```lm2
db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ffc.h:3338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3338)

Source: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_488d49dfcff1691e"></a>
## `freeRedisRunLoop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `redisRunLoop` | `@RedisRunLoop` | macOS run-loop adapter for a Redis asynchronous connection to release. † |

**LMX result type:** `int`.

```c
static int freeRedisRunLoop ( RedisRunLoop * redisRunLoop )
```

**Native result:** `int`.

**Call shape [`freeRedisRunLoop`](../db.lm2#L20034):**

```lm2
db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-48)

Source: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_622ed1acc07f52ac"></a>
## `freeReplyObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reply` | `@` | Redis RESP reply tree, including nested arrays and string values, to release. † |

```c
void freeReplyObject ( void * reply )
```

Function to free the reply objects hiredis returns by default.

Free a reply object

**Native result:** `void`.

**Upstream usage excerpt:**

```c

if (reply->type == REDIS_REPLY_INTEGER) {
    printf("%s reply: %lld\n", argv[0], reply->integer);
}

freeReplyObject(reply);

/* Clean up */
for (size_t i = 2; i < (n + 2); i++) {
    free(argv[i]);
}

free(argv);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

**Call shape [`freeReplyObject`](../db.lm2#L19968):**

```lm2
db\redis\hiredis\freeReplyObject(input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-91)

Source: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136) · [hiredis.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L47) · [hiredis.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L90) · [hiredis.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L136)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: freeReplyObject](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137)


<a id="method-capi_bdfd54abc10f2e40"></a>
## `hi_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `size_t` | Number of zero-initialized elements to allocate. † |
| `size` | `size_t` | Requested byte size of each allocated block or element. † |

**LMX result type:** `@`.

```c
void * hi_calloc ( size_t nmemb , size_t size )
```

**Native result:** `void *`.

**Call shape [`hi_calloc`](../db.lm2#L20438):**

```lm2
db\redis\hiredis\hi_calloc(input_nmemb input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [alloc.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-70)

**Implementation in header:** [alloc.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-62)

Source: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d7b9f5be111eda8f"></a>
## `hi_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing allocation to resize or release. † |

```c
void hi_free ( void * ptr )
```

**Native result:** `void`.

**Call shape [`hi_free`](../db.lm2#L19954):**

```lm2
db\redis\hiredis\hi_free(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [alloc.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-86)

**Implementation in header:** [alloc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-78)

Source: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_db3d2228f8aae427"></a>
## `hi_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested byte size of each allocated block or element. † |

**LMX result type:** `@`.

```c
void * hi_malloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`hi_malloc`](../db.lm2#L20447):**

```lm2
db\redis\hiredis\hi_malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [alloc.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-66)

**Implementation in header:** [alloc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-58)

Source: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5ee611f80c09ef31"></a>
## `hi_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing allocation to resize or release. † |
| `size` | `size_t` | Requested byte size of each allocated block or element. † |

**LMX result type:** `@`.

```c
void * hi_realloc ( void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape [`hi_realloc`](../db.lm2#L18158):**

```lm2
db\redis\hiredis\hi_realloc(input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [alloc.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-78)

**Implementation in header:** [alloc.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-70)

Source: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_561f2934b320712c"></a>
## `hi_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * hi_strdup ( const char * str )
```

**Native result:** `char *`.

**Call shape [`hi_strdup`](../db.lm2#L17290):**

```lm2
db\redis\hiredis\hi_strdup(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [alloc.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-82)

**Implementation in header:** [alloc.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-74)

Source: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5f2e7f93f9abcdca"></a>
## `hiredisResetAllocators`

### Arguments

No arguments.

```c
void hiredisResetAllocators ( void )
```

Reset allocators to use libc defaults

**Native result:** `void`.

**Call shape [`hiredisResetAllocators`](../db.lm2#L19510):**

```lm2
db\redis\hiredis\hiredisResetAllocators()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [alloc.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-54)

Source: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1deb0c51eaec7ca4"></a>
## `hiredisSetAllocators`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ha` | `@hiredisAllocFuncs` | Allocation function table used for hiredis memory management. † |

**LMX result type:** `hiredisAllocFuncs`.

```c
hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )
```

Override hiredis' allocators with ones supplied by the user

**Native result:** `hiredisAllocFuncs`.

**Call shape [`hiredisSetAllocators`](../db.lm2#L20103):**

```lm2
db\redis\hiredis\hiredisSetAllocators(input_ha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [alloc.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-45)

Source: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50) · [alloc.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/alloc.c#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7fd1700a46455e14"></a>
## `on_handle_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@uv_handle_t` | libuv handle whose close callback releases the associated Redis event-adapter state. † |

```c
static void on_handle_close ( uv_handle_t * handle )
```

**Native result:** `void`.

**Call shape [`on_handle_close`](../db.lm2#L20323):**

```lm2
db\redis\hiredis\on_handle_close(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-91)

Source: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0726c60d4af8a88"></a>
## `on_timer_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@uv_handle_t` | libuv handle whose close callback releases the associated Redis event-adapter state. † |

```c
static void on_timer_close ( uv_handle_t * handle )
```

**Native result:** `void`.

**Call shape [`on_timer_close`](../db.lm2#L20328):**

```lm2
db\redis\hiredis\on_timer_close(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-81)

Source: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7662d148aeb4ac9f"></a>
## `redisAeAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisAeAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisAeAddRead`](../db.lm2#L19741):**

```lm2
db\redis\hiredis\redisAeAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-59)

Source: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a729ce022c8e7f65"></a>
## `redisAeAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisAeAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisAeAddWrite`](../db.lm2#L19746):**

```lm2
db\redis\hiredis\redisAeAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-77)

Source: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_52bd84af92e0f68e"></a>
## `redisAeAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `loop` | `@aeEventLoop` | Host event-loop instance to which the asynchronous Redis connection is attached. † |
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

**LMX result type:** `int`.

```c
static int redisAeAttach ( aeEventLoop * loop , redisAsyncContext * ac )
```

**Native result:** `int`.

**Call shape [`redisAeAttach`](../db.lm2#L18254):**

```lm2
db\redis\hiredis\redisAeAttach(input_loop input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-102)

Source: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_061c000d7963d72d"></a>
## `redisAeCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisAeCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisAeCleanup`](../db.lm2#L19751):**

```lm2
db\redis\hiredis\redisAeCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-95)

Source: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ab61925b09a6219d"></a>
## `redisAeDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisAeDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisAeDelRead`](../db.lm2#L19756):**

```lm2
db\redis\hiredis\redisAeDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-68)

Source: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bae0f1fffd9ea52f"></a>
## `redisAeDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisAeDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisAeDelWrite`](../db.lm2#L19761):**

```lm2
db\redis\hiredis\redisAeDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-86)

Source: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7475fa512fa446ec"></a>
## `redisAeReadEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `el` | `@aeEventLoop` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `fd` | `int` | Socket descriptor used by the Redis connection or event adapter. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `mask` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static void redisAeReadEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape [`redisAeReadEvent`](../db.lm2#L18234):**

```lm2
db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-45)

Source: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5638c67dfc8c135e"></a>
## `redisAeWriteEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `el` | `@aeEventLoop` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `fd` | `int` | Socket descriptor used by the Redis connection or event adapter. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `mask` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static void redisAeWriteEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape [`redisAeWriteEvent`](../db.lm2#L18242):**

```lm2
db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ae.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-52)

Source: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_17e4234e0279bd7a"></a>
## `redisAppendCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int redisAppendCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `int`.

**Call form `redisAppendCommand`:** variadic arguments require a finite typed specialization

**C implementation:** [hiredis.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1160)

Source: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)


<a id="method-capi_61a4b4b1d14d8b7a"></a>
## `redisAppendCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const_char_ptr_ptr` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const_size_t_ptr` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `int`.

```c
int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Call shape [`redisAppendCommandArgv`](../db.lm2#L18708):**

```lm2
db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1170)

Source: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAppendCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)


<a id="method-capi_22ad5640fbe781bb"></a>
## `redisAppendFormattedCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `cmd` | `const_char_ptr` | Already RESP-formatted command bytes to queue or send. † |
| `len` | `size_t` | Length of the RESP-formatted command in bytes. † |

**LMX result type:** `int`.

```c
int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )
```

Write a formatted command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

**Native result:** `int`.

**Call shape [`redisAppendFormattedCommand`](../db.lm2#L18623):**

```lm2
db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1129)

Source: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342) · [hiredis.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L340)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAppendFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)


<a id="method-capi_0b1ee0ce1c286c18"></a>
## `redisAsyncCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int redisAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , ... )
```

**Native result:** `int`.

**Call form `redisAsyncCommand`:** variadic arguments require a finite typed specialization

**Upstream usage excerpt:**

```c
    }

    redisPollAttach(c);
    redisAsyncSetConnectCallback(c,connectCallback);
    redisAsyncSetDisconnectCallback(c,disconnectCallback);
    redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
    redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
    while (!exit_loop)
    {
        redisPollTick(c, 0.1);
    }
    return 0;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**C implementation:** [async.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-985)

Source: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144)


<a id="method-capi_a431c12dac94a1fb"></a>
## `redisAsyncCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const_char_ptr_ptr` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const_size_t_ptr` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `int`.

```c
int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Call shape [`redisAsyncCommandArgv`](../db.lm2#L18475):**

```lm2
db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-994)

Source: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)


<a id="method-capi_0c4e7861afb94ae4"></a>
## `redisAsyncConnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnect ( const char * ip , int port )
```

**Native result:** `redisAsyncContext *`.

**Upstream usage excerpt:**

```c
}

int main (int argc, char **argv) {
    signal(SIGPIPE, SIG_IGN);

    redisAsyncContext *c = redisAsyncConnect("127.0.0.1", 6379);
    if (c->err) {
        /* Let *c leak for now... */
        printf("Error: %s\n", c->errstr);
        return 1;
    }

    redisPollAttach(c);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Call shape [`redisAsyncConnect`](../db.lm2#L17889):**

```lm2
db\redis\hiredis\redisAsyncConnect(input_ip input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-201)

Source: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120)


<a id="method-capi_83edad76e9bec3a1"></a>
## `redisAsyncConnectBind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const_char_ptr` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectBind`](../db.lm2#L17922):**

```lm2
db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-207)

Source: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectBind](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)


<a id="method-capi_09de4a221fa36d19"></a>
## `redisAsyncConnectBindWithReuse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const_char_ptr` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectBindWithReuse`](../db.lm2#L17929):**

```lm2
db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-215)

Source: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectBindWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)


<a id="method-capi_1ecfffa584a16868"></a>
## `redisAsyncConnectUnix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectUnix ( const char * path )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectUnix`](../db.lm2#L17267):**

```lm2
db\redis\hiredis\redisAsyncConnectUnix(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-224)

Source: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)


<a id="method-capi_6ec48896532c5ceb"></a>
## `redisAsyncConnectWithOptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_redisOptions` | Redis connection options: endpoint, connection flags, timeout and callback-related settings. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )
```

Functions that proxy to hiredis

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectWithOptions`](../db.lm2#L20054):**

```lm2
db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-172)

Source: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119) · [async.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/async.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)


<a id="method-capi_58e2fd3c29629174"></a>
## `redisAsyncDisconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncDisconnect ( redisAsyncContext * ac )
```

Tries to do a clean disconnect from Redis, meaning it stops new commands from being issued, but tries to flush the output buffer and execute callbacks for all remaining replies. When this function is called from a callback, there might be more replies and we can safely defer disconnecting to redisProcessCallbacks(). Otherwise, we can only disconnect immediately when there are no pending callbacks.

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    redisReply *reply = r;
    if (reply == NULL) return;
    printf("argv[%s]: %s\n", (char*)privdata, reply->str);

    /* Disconnect after receiving the reply to GET */
    redisAsyncDisconnect(c);
}

void connectCallback(const redisAsyncContext *c, int status) {
    if (status != REDIS_OK) {
        printf("Error: %s\n", c->errstr);
        exit_loop = 1;
        return;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Call shape [`redisAsyncDisconnect`](../db.lm2#L20148):**

```lm2
db\redis\hiredis\redisAsyncDisconnect(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-460)

Source: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131) · [example-poll.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L19)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncDisconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131)


<a id="method-capi_ebf5fb4dd47db3ec"></a>
## `redisAsyncFormattedCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `cmd` | `const_char_ptr` | Already RESP-formatted command bytes to queue or send. † |
| `len` | `size_t` | Length of the RESP-formatted command in bytes. † |

**LMX result type:** `int`.

```c
int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )
```

**Native result:** `int`.

**Call shape [`redisAsyncFormattedCommand`](../db.lm2#L18435):**

```lm2
db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1006)

Source: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncFormattedCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)


<a id="method-capi_90ab66d82a8938c0"></a>
## `redisAsyncFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncFree ( redisAsyncContext * ac )
```

Free the async context. When this function is called from a callback, control needs to be returned to redisProcessCallbacks() before actual free'ing. To do so, a flag is set on the context which is picked up by redisProcessCallbacks(). Otherwise, the context is immediately free'd.

**Native result:** `void`.

**Call shape [`redisAsyncFree`](../db.lm2#L20156):**

```lm2
db\redis\hiredis\redisAsyncFree(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-415)

Source: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)


<a id="method-capi_3ec6cf1138b5bda5"></a>
## `redisAsyncHandleRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncHandleRead ( redisAsyncContext * ac )
```

Handle read/write events

This function should be called when the socket is readable.
It processes all replies that can be read and executes their callbacks.

**Native result:** `void`.

**Call shape [`redisAsyncHandleRead`](../db.lm2#L20162):**

```lm2
db\redis\hiredis\redisAsyncHandleRead(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-724)

Source: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134) · [async.h:135](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncHandleRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)


<a id="method-capi_4c8f658626d0a607"></a>
## `redisAsyncHandleTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncHandleTimeout ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape [`redisAsyncHandleTimeout`](../db.lm2#L20167):**

```lm2
db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-776)

Source: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncHandleTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)


<a id="method-capi_d0b3b4254736f724"></a>
## `redisAsyncHandleWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncHandleWrite ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape [`redisAsyncHandleWrite`](../db.lm2#L20172):**

```lm2
db\redis\hiredis\redisAsyncHandleWrite(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-759)

Source: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncHandleWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)


<a id="method-capi_e069a9fa84543ce1"></a>
## `redisAsyncRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncRead ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape [`redisAsyncRead`](../db.lm2#L20177):**

```lm2
db\redis\hiredis\redisAsyncRead(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-709)

Source: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)


<a id="method-capi_ef18b315062a682b"></a>
## `redisAsyncSetConnectCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisConnectCallback` | Callback notified when the asynchronous Redis connection succeeds or fails. † |

**LMX result type:** `int`.

```c
int redisAsyncSetConnectCallback ( redisAsyncContext * ac , redisConnectCallback * fn )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    printf("Error: %s\n", c->errstr);
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Call shape [`redisAsyncSetConnectCallback`](../db.lm2#L18487):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-252)

Source: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetConnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125)


<a id="method-capi_dd0ed4396cfc86f6"></a>
## `redisAsyncSetConnectCallbackNC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisConnectCallbackNC` | Callback notified when the asynchronous Redis connection succeeds or fails. † |

**LMX result type:** `int`.

```c
int redisAsyncSetConnectCallbackNC ( redisAsyncContext * ac , redisConnectCallbackNC * fn )
```

**Native result:** `int`.

**Call shape [`redisAsyncSetConnectCallbackNC`](../db.lm2#L18499):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-256)

Source: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetConnectCallbackNC](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)


<a id="method-capi_06aaf1ab1be2401e"></a>
## `redisAsyncSetDisconnectCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisDisconnectCallback` | Callback notified when the asynchronous Redis connection disconnects. † |

**LMX result type:** `int`.

```c
int redisAsyncSetDisconnectCallback ( redisAsyncContext * ac , redisDisconnectCallback * fn )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
}
return 0;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Call shape [`redisAsyncSetDisconnectCallback`](../db.lm2#L18511):**

```lm2
db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-260)

Source: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetDisconnectCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127)


<a id="method-capi_a64d0373cb5c13d2"></a>
## `redisAsyncSetPushCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisAsyncPushFn` | Handler for unsolicited RESP3 push messages from Redis. † |

**LMX result type:** `@redisAsyncPushFn`.

```c
redisAsyncPushFn * redisAsyncSetPushCallback ( redisAsyncContext * ac , redisAsyncPushFn * fn )
```

**Native result:** `redisAsyncPushFn *`.

**Call shape [`redisAsyncSetPushCallback`](../db.lm2#L18417):**

```lm2
db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1011)

Source: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)


<a id="method-capi_2e09b5ef036246fd"></a>
## `redisAsyncSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `int`.

```c
int redisAsyncSetTimeout ( redisAsyncContext * ac , struct timeval tv )
```

**Native result:** `int`.

**Call shape [`redisAsyncSetTimeout`](../db.lm2#L18559):**

```lm2
db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1017)

Source: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)


<a id="method-capi_a69c5aa3d3c638dc"></a>
## `redisAsyncWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncWrite ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape [`redisAsyncWrite`](../db.lm2#L20182):**

```lm2
db\redis\hiredis\redisAsyncWrite(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-741)

Source: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisAsyncWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)


<a id="method-capi_0105c75108213bcd"></a>
## `redisBufferRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisBufferRead ( redisContext * c )
```

Use this function to handle a read event on the descriptor. It will try and read some bytes from the socket and feed them to the reply parser.

After this function is called, you may use redisGetReplyFromReader to
see if there is a reply available.

**Native result:** `int`.

**Call shape [`redisBufferRead`](../db.lm2#L20194):**

```lm2
db\redis\hiredis\redisBufferRead(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-983)

Source: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisBufferRead](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)


<a id="method-capi_a52bcefafbc2c14e"></a>
## `redisBufferWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `done` | `@int` | Receives whether all pending Redis output has been written. † |

**LMX result type:** `int`.

```c
int redisBufferWrite ( redisContext * c , int * done )
```

Write the output buffer to the socket.

Returns REDIS_OK when the buffer is empty, or (a part of) the buffer was
successfully written to the socket. When the buffer is empty after the
write operation, "done" is set to 1 (if given).

Returns REDIS_ERR if an unrecoverable error occurred in the underlying
c->funcs->write function.

**Native result:** `int`.

**Call shape [`redisBufferWrite`](../db.lm2#L18761):**

```lm2
db\redis\hiredis\redisBufferWrite(input_c input_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1011)

Source: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331) · [hiredis.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L1002)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisBufferWrite](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)


<a id="method-capi_5f8b85a8c33b2c87"></a>
## `redisCheckConnectDone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `completed` | `@int` | Receives whether the asynchronous socket connection has completed. † |

**LMX result type:** `int`.

```c
int redisCheckConnectDone ( redisContext * c , int * completed )
```

**Native result:** `int`.

**Call shape [`redisCheckConnectDone`](../db.lm2#L18749):**

```lm2
db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-375)

Source: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_559ad4b4f88b4b10"></a>
## `redisCheckSocketError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisCheckSocketError ( redisContext * c )
```

**Native result:** `int`.

**Call shape [`redisCheckSocketError`](../db.lm2#L20199):**

```lm2
db\redis\hiredis\redisCheckSocketError(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-433)

Source: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_180454d543fad9c2"></a>
## `redisCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@`.

```c
void * redisCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `void *`.

**Call form `redisCommand`:** variadic arguments require a finite typed specialization

**Upstream usage excerpt:**

```c
    }
    exit(1);
}

/* PING server */
reply = redisCommand(c,"PING");
printf("PING: %s\n", reply->str);
freeReplyObject(reply);

/* Set a key */
reply = redisCommand(c,"SET %s %s", "foo", "hello world");
printf("SET: %s\n", reply->str);
freeReplyObject(reply);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

**C implementation:** [hiredis.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1217)

Source: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356)


<a id="method-capi_b917bba49abc7171"></a>
## `redisCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const_char_ptr_ptr` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const_size_t_ptr` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `@`.

```c
void * redisCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `void *`.

**Upstream usage excerpt:**

```c
}

/* Execute the command using redisCommandArgv.  We're sending the arguments with
 * two explicit arrays.  One for each argument's string, and the other for its
 * length. */
reply = redisCommandArgv(c, n + 2, (const char **)argv, (const size_t*)argvlen);

if (reply == NULL || c->err) {
    fprintf(stderr, "Error:  Couldn't execute redisCommandArgv\n");
    exit(1);
}

if (reply->type == REDIS_REPLY_INTEGER) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

**Call shape [`redisCommandArgv`](../db.lm2#L18723):**

```lm2
db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1225)

Source: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357)


<a id="method-capi_0f369f836396b201"></a>
## `redisConnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnect ( const char * ip , int port )
```

Connect to a Redis instance. On error the field error in the returned context will be set to the return value of the error function. When no set of reply functions is given, the default set will be used.

**Native result:** `redisContext *`.

**Call shape [`redisConnect`](../db.lm2#L17902):**

```lm2
db\redis\hiredis\redisConnect(input_ip input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-885)

Source: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)


<a id="method-capi_8056b9b91dddc767"></a>
## `redisConnectBindNonBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const_char_ptr` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectBindNonBlock`](../db.lm2#L17942):**

```lm2
db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-905)

Source: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectBindNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)


<a id="method-capi_99d77ffa2485b14b"></a>
## `redisConnectBindNonBlockWithReuse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const_char_ptr` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectBindNonBlockWithReuse`](../db.lm2#L17949):**

```lm2
db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-914)

Source: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectBindNonBlockWithReuse](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)


<a id="method-capi_94582831454d18d9"></a>
## `redisConnectFd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `redisFD` | Socket descriptor used by the Redis connection or event adapter. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectFd ( redisFD fd )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectFd`](../db.lm2#L19600):**

```lm2
db\redis\hiredis\redisConnectFd(input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-943)

Source: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)


<a id="method-capi_2df90ea392573b13"></a>
## `redisConnectNonBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectNonBlock ( const char * ip , int port )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectNonBlock`](../db.lm2#L17908):**

```lm2
db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-898)

Source: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)


<a id="method-capi_7eb0d7c9a7b51076"></a>
## `redisConnectUnix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectUnix ( const char * path )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectUnix`](../db.lm2#L17276):**

```lm2
db\redis\hiredis\redisConnectUnix(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-923)

Source: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectUnix](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)


<a id="method-capi_9e08f133778f5b47"></a>
## `redisConnectUnixNonBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectUnixNonBlock ( const char * path )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectUnixNonBlock`](../db.lm2#L17281):**

```lm2
db\redis\hiredis\redisConnectUnixNonBlock(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-936)

Source: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectUnixNonBlock](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)


<a id="method-capi_3b8a2746a2ea4b2f"></a>
## `redisConnectUnixWithTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `tv` | `const_struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectUnixWithTimeout ( const char * path , const struct timeval tv )
```

**Native result:** `redisContext *`.

**Upstream usage excerpt:**

```c

int port = (argc > 2) ? atoi(argv[2]) : 6379;

struct timeval timeout = { 1, 500000 }; // 1.5 seconds
if (isunix) {
    c = redisConnectUnixWithTimeout(hostname, timeout);
} else {
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

**Call shape [`redisConnectUnixWithTimeout`](../db.lm2#L17877):**

```lm2
db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-929)

Source: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectUnixWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308)


<a id="method-capi_56cc03626d7bd5c0"></a>
## `redisConnectWithOptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_redisOptions` | Redis connection options: endpoint, connection flags, timeout and callback-related settings. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectWithOptions ( const redisOptions * options )
```

**Native result:** `redisContext *`.

**Upstream usage excerpt:**

```c
REDIS_OPTIONS_SET_PRIVDATA(&o, &invalidations, privdata_dtor);

/* Set our custom PUSH message handler */
o.push_cb = pushReplyHandler;

c = redisConnectWithOptions(&o);
if (c == NULL || c->err)
    panicAbort("Connection error:  %s", c ? c->errstr : "OOM");

/* Enable RESP3 and turn on client tracking */
enableClientTracking(c);

/* Set some keys and then read them back.  Once we do that, Redis will deliver
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis 6+ с RESP3, без обязательного TLS/auth; тестовые key:* будут изменены.

**Call shape [`redisConnectWithOptions`](../db.lm2#L20063):**

```lm2
db\redis\hiredis\redisConnectWithOptions(input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-815)

Source: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectWithOptions](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299)


<a id="method-capi_13bae3d6d987b06a"></a>
## `redisConnectWithTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const_char_ptr` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `tv` | `const_struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectWithTimeout ( const char * ip , int port , const struct timeval tv )
```

**Native result:** `redisContext *`.

**Upstream usage excerpt:**

```c

struct timeval timeout = { 1, 500000 }; // 1.5 seconds
if (isunix) {
    c = redisConnectUnixWithTimeout(hostname, timeout);
} else {
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
    } else {
        printf("Connection error: can't allocate redis context\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

**Call shape [`redisConnectWithTimeout`](../db.lm2#L17983):**

```lm2
db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-891)

Source: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisConnectWithTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301)


<a id="method-capi_2d3ce92b3f6ff183"></a>
## `redisContextConnectBindTcp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `addr` | `const_char_ptr` | Redis server host/address to connect to. † |
| `port` | `int` | Network port number for the endpoint. † |
| `timeout` | `@const_struct_timeval` | Maximum connection-establishment wait as a timeval interval. † |
| `source_addr` | `const_char_ptr` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `int`.

```c
int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )
```

**Native result:** `int`.

**Call shape [`redisContextConnectBindTcp`](../db.lm2#L18593):**

```lm2
db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-701)

Source: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_755dc136337c847d"></a>
## `redisContextConnectTcp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `addr` | `const_char_ptr` | Redis server host/address to connect to. † |
| `port` | `int` | Network port number for the endpoint. † |
| `timeout` | `@const_struct_timeval` | Maximum connection-establishment wait as a timeval interval. † |

**LMX result type:** `int`.

```c
int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )
```

**Native result:** `int`.

**Call shape [`redisContextConnectTcp`](../db.lm2#L18575):**

```lm2
db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-696)

Source: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c80eaa03ef3b2bda"></a>
## `redisContextConnectUnix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `timeout` | `@const_struct_timeval` | Maximum connection-establishment wait as a timeval interval. † |

**LMX result type:** `int`.

```c
int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )
```

**Native result:** `int`.

**Call shape [`redisContextConnectUnix`](../db.lm2#L18607):**

```lm2
db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-707)

Source: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b9af3248c2275f09"></a>
## `redisContextSetTcpUserTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `timeout` | `uint` | TCP user timeout in milliseconds for unacknowledged or unsent connection data. † |

**LMX result type:** `int`.

```c
int redisContextSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

**Native result:** `int`.

**Call shape [`redisContextSetTcpUserTimeout`](../db.lm2#L18834):**

```lm2
db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-265)

Source: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_08d3713f7c867bd6"></a>
## `redisContextSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `tv` | `const_struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `int`.

```c
int redisContextSetTimeout ( redisContext * c , const struct timeval tv )
```

**Native result:** `int`.

**Call shape [`redisContextSetTimeout`](../db.lm2#L18667):**

```lm2
db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-455)

Source: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_128bca8e69906960"></a>
## `redisCreateSSLContext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cacert_filename` | `const_char_ptr` | Certificate-authority certificate file used to verify the Redis TLS peer. † |
| `capath` | `const_char_ptr` | Directory containing trusted certificate-authority certificates. † |
| `cert_filename` | `const_char_ptr` | Client certificate file used for Redis TLS authentication. † |
| `private_key_filename` | `const_char_ptr` | Private-key file corresponding to the client TLS certificate. † |
| `server_name` | `const_char_ptr` | TLS server name used for certificate validation and server-name indication. † |
| `error` | `@redisSSLContextError` | Receives the reason TLS-context creation failed. † |

**LMX result type:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContext ( const char * cacert_filename , const char * capath , const char * cert_filename , const char * private_key_filename , const char * server_name , redisSSLContextError * error )
```

Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.

cacert_filename is an optional name of a CA certificate/bundle file to load
and use for validation.

capath is an optional directory path where trusted CA certificate files are
stored in an OpenSSL-compatible structure.

cert_filename and private_key_filename are optional names of a client side
certificate and private key files to use for authentication. They need to
be both specified or omitted.

server_name is an optional and will be used as a server name indication
(SNI) TLS extension. Note that it is NOT matched against the certificate
the peer presents: to bind the connection to a specific peer identity, use
redisCreateSSLContextWithOptions() with the verify_name option.

If error is non-null, it will be populated in case the context creation fails
(returning a NULL).

redisSSLContext helper context initialization.

**Native result:** `redisSSLContext *`.

**Call shape [`redisCreateSSLContext`](../db.lm2#L17772):**

```lm2
db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ssl.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-251)

Source: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117) · [hiredis_ssl.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L140) · [ssl.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45a93c32c3d73347"></a>
## `redisCreateSSLContextWithOptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@redisSSLOptions` | Redis connection options: endpoint, connection flags, timeout and callback-related settings. † |
| `error` | `@redisSSLContextError` | Receives the reason TLS-context creation failed. † |

**LMX result type:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )
```

Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. This is a more extensible version of redisCreateSSLContext().

options contains a structure of SSL options to use.

If error is non-null, it will be populated in case the context creation fails
(returning a NULL).

**Native result:** `redisSSLContext *`.

**Call shape [`redisCreateSSLContextWithOptions`](../db.lm2#L18881):**

```lm2
db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ssl.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-312)

Source: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153) · [hiredis_ssl.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L144)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_955be16b68d646f4"></a>
## `redisEnableKeepAlive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisEnableKeepAlive ( redisContext * c )
```

Enable connection KeepAlive.

**Native result:** `int`.

**Call shape [`redisEnableKeepAlive`](../db.lm2#L20205):**

```lm2
db\redis\hiredis\redisEnableKeepAlive(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-962)

Source: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisEnableKeepAlive](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)


<a id="method-capi_7f76854790dd2ded"></a>
## `redisEnableKeepAliveWithInterval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `interval` | `int` | TCP keepalive probe interval in seconds. † |

**LMX result type:** `int`.

```c
int redisEnableKeepAliveWithInterval ( redisContext * c , int interval )
```

**Native result:** `int`.

**Call shape [`redisEnableKeepAliveWithInterval`](../db.lm2#L18686):**

```lm2
db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-957)

Source: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisEnableKeepAliveWithInterval](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)


<a id="method-capi_2d3cb82f2fc80432"></a>
## `redisFormatCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@@char` | Receives the newly formatted Redis protocol command buffer. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int redisFormatCommand ( char * * target , const char * format , ... )
```

**Native result:** `int`.

**Call form `redisFormatCommand`:** variadic arguments require a finite typed specialization

**C implementation:** [hiredis.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-572)

Source: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)


<a id="method-capi_b605fa0d5546549d"></a>
## `redisFormatCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@@char` | Receives the newly formatted Redis protocol command buffer. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const_char_ptr_ptr` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const_size_t_ptr` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `longlong`.

```c
long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )
```

Format a command according to the Redis protocol. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

**Native result:** `long long`.

**Call shape [`redisFormatCommandArgv`](../db.lm2#L18915):**

```lm2
db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-649)

Source: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142) · [hiredis.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L644)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFormatCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)


<a id="method-capi_4a84191e1a0e863d"></a>
## `redisFormatSdsCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@sds` | Redis dynamic string containing character data and a stored length. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const_char_ptr_ptr` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const_size_t_ptr` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `longlong`.

```c
long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )
```

Format a command according to the Redis protocol using an sds string and sdscatfmt for the processing of arguments. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

**Native result:** `long long`.

**Call shape [`redisFormatSdsCommandArgv`](../db.lm2#L18991):**

```lm2
db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-593)

Source: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143) · [hiredis.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFormatSdsCommandArgv](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)


<a id="method-capi_14aab942ef923835"></a>
## `redisFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

```c
void redisFree ( redisContext * c )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
    } else {
        printf("Connection error: can't allocate redis context\n");
    }
    exit(1);
}

/* PING server */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis по host/port либо Unix socket; по умолчанию 127.0.0.1:6379.

**Call shape [`redisFree`](../db.lm2#L20242):**

```lm2
db\redis\hiredis\redisFree(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-737)

Source: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328)


<a id="method-capi_2f2e9b9f58f0ccdd"></a>
## `redisFreeCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cmd` | `@char` | Command buffer previously allocated by the Redis formatter. † |

```c
void redisFreeCommand ( char * cmd )
```

**Native result:** `void`.

**Call shape [`redisFreeCommand`](../db.lm2#L20043):**

```lm2
db\redis\hiredis\redisFreeCommand(input_cmd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-687)

Source: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFreeCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)


<a id="method-capi_a5f503659de112ca"></a>
## `redisFreeKeepFd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `redisFD`.

```c
redisFD redisFreeKeepFd ( redisContext * c )
```

**Native result:** `redisFD`.

**Call shape [`redisFreeKeepFd`](../db.lm2#L20234):**

```lm2
db\redis\hiredis\redisFreeKeepFd(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-764)

Source: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFreeKeepFd](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)


<a id="method-capi_fbc98851836ec6dd"></a>
## `redisFreeSSLContext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `redis_ssl_ctx` | `@redisSSLContext` | Redis TLS configuration context with certificate trust, client credentials and server-name settings. † |

```c
void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )
```

Free a previously created OpenSSL context.

**Native result:** `void`.

**Call shape [`redisFreeSSLContext`](../db.lm2#L20295):**

```lm2
db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ssl.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-228)

Source: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159) · [hiredis_ssl.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L156)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_4b805eb7ae50ca2a"></a>
## `redisFreeSdsCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cmd` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void redisFreeSdsCommand ( sds cmd )
```

**Native result:** `void`.

**Call shape [`redisFreeSdsCommand`](../db.lm2#L20357):**

```lm2
db\redis\hiredis\redisFreeSdsCommand(input_cmd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-640)

Source: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisFreeSdsCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)


<a id="method-capi_f7ac7d2f306ce3e6"></a>
## `redisGetReply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `reply` | `@@` | Receives the parsed Redis RESP reply object. † |

**LMX result type:** `int`.

```c
int redisGetReply ( redisContext * c , void * * reply )
```

In a blocking context, this function first checks if there are unconsumed replies to return and returns one if so. Otherwise, it flushes the output buffer to the socket and reads until it has a reply. In a non-blocking context, it will return unconsumed replies until there are no more.

**Native result:** `int`.

**Call shape [`redisGetReply`](../db.lm2#L18802):**

```lm2
db\redis\hiredis\redisGetReply(input_c input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1073)

Source: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337) · [hiredis.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisGetReply](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)


<a id="method-capi_fa0c23fefdb1d5e7"></a>
## `redisGetReplyFromReader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `reply` | `@@` | Receives the parsed Redis RESP reply object. † |

**LMX result type:** `int`.

```c
int redisGetReplyFromReader ( redisContext * c , void * * reply )
```

Get a reply from our reader or set an error in the context.

**Native result:** `int`.

**Call shape [`redisGetReplyFromReader`](../db.lm2#L18809):**

```lm2
db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1052)

Source: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338) · [hiredis.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L1051)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisGetReplyFromReader](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)


<a id="method-capi_5b6ff81e5e32a64c"></a>
## `redisInitOpenSSL`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int redisInitOpenSSL ( void )
```

Helper function to initialize the OpenSSL library.

OpenSSL requires one-time initialization before it can be used. Callers should
call this function only once, and only if OpenSSL is not directly initialized
elsewhere.

**Native result:** `int`.

**Call shape [`redisInitOpenSSL`](../db.lm2#L19479):**

```lm2
db\redis\hiredis\redisInitOpenSSL()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [ssl.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-188)

Source: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_881242c51dc4465a"></a>
## `redisInitiateSSL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `ssl` | `@struct_ssl_st` | OpenSSL session object used to secure this Redis connection. † |

**LMX result type:** `int`.

```c
int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )
```

Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.

**Native result:** `int`.

**Call shape [`redisInitiateSSL`](../db.lm2#L18822):**

```lm2
db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ssl.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-499)

Source: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175) · [hiredis_ssl.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L171)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bbf6dab8cef20c5c"></a>
## `redisInitiateSSLWithContext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `redis_ssl_ctx` | `@redisSSLContext` | Redis TLS configuration context with certificate trust, client credentials and server-name settings. † |

**LMX result type:** `int`.

```c
int redisInitiateSSLWithContext ( redisContext * c , redisSSLContext * redis_ssl_ctx )
```

Initiate SSL on an existing redisContext.

This is similar to redisInitiateSSL() but does not require the caller
to directly interact with OpenSSL, and instead uses a redisSSLContext
previously created using redisCreateSSLContext().

A wrapper around redisSSLConnect() for users who use redisSSLContext and don't
manage their own SSL objects.

**Native result:** `int`.

**Call shape [`redisInitiateSSLWithContext`](../db.lm2#L18787):**

```lm2
db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ssl.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-508)

Source: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161) · [hiredis_ssl.h:169](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L169) · [ssl.c:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6d2b8c8fc8f22c10"></a>
## `redisIvykisAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisIvykisAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisIvykisAddRead`](../db.lm2#L19766):**

```lm2
db\redis\hiredis\redisIvykisAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-22)

Source: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5344a5e34dddbe7a"></a>
## `redisIvykisAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisIvykisAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisIvykisAddWrite`](../db.lm2#L19771):**

```lm2
db\redis\hiredis\redisIvykisAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-32)

Source: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_803804b828958406"></a>
## `redisIvykisAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

**LMX result type:** `int`.

```c
static int redisIvykisAttach ( redisAsyncContext * ac )
```

**Native result:** `int`.

**Call shape [`redisIvykisAttach`](../db.lm2#L20122):**

```lm2
db\redis\hiredis\redisIvykisAttach(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-49)

Source: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ad04ea2705820db9"></a>
## `redisIvykisCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisIvykisCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisIvykisCleanup`](../db.lm2#L19776):**

```lm2
db\redis\hiredis\redisIvykisCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-42)

Source: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f15ba7c54ba3f3dd"></a>
## `redisIvykisDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisIvykisDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisIvykisDelRead`](../db.lm2#L19781):**

```lm2
db\redis\hiredis\redisIvykisDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-27)

Source: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2a420727fbda1435"></a>
## `redisIvykisDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisIvykisDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisIvykisDelWrite`](../db.lm2#L19786):**

```lm2
db\redis\hiredis\redisIvykisDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-37)

Source: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_dc3a8b21b9b1293c"></a>
## `redisIvykisReadEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisIvykisReadEvent ( void * arg )
```

**Native result:** `void`.

**Call shape [`redisIvykisReadEvent`](../db.lm2#L19700):**

```lm2
db\redis\hiredis\redisIvykisReadEvent(input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-12)

Source: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_930d0977ca12c002"></a>
## `redisIvykisWriteEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisIvykisWriteEvent ( void * arg )
```

**Native result:** `void`.

**Call shape [`redisIvykisWriteEvent`](../db.lm2#L19705):**

```lm2
db\redis\hiredis\redisIvykisWriteEvent(input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ivykis.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-17)

Source: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1a890f2e8ae171a5"></a>
## `redisKeepAlive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `interval` | `int` | TCP keepalive probe interval in seconds. † |

**LMX result type:** `int`.

```c
int redisKeepAlive ( redisContext * c , int interval )
```

**Native result:** `int`.

**Call shape [`redisKeepAlive`](../db.lm2#L18692):**

```lm2
db\redis\hiredis\redisKeepAlive(input_c input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-201)

Source: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_02a4049c28ffb981"></a>
## `redisLibevAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibevAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibevAddRead`](../db.lm2#L19791):**

```lm2
db\redis\hiredis\redisLibevAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-67)

Source: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0f5f29223203528c"></a>
## `redisLibevAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibevAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibevAddWrite`](../db.lm2#L19796):**

```lm2
db\redis\hiredis\redisLibevAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-89)

Source: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d697c81ed25abb1d"></a>
## `redisLibevAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@EV_P__redisAsyncContext` | Asynchronous Redis connection to register with the libev loop passed through EV_P_. † |

**LMX result type:** `int`.

```c
static int redisLibevAttach ( EV_P_ redisAsyncContext * ac )
```

**Native result:** `int`.

**Call shape [`redisLibevAttach`](../db.lm2#L20006):**

```lm2
db\redis\hiredis\redisLibevAttach(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-151)

Source: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9d87d56092f09fcd"></a>
## `redisLibevCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibevCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibevCleanup`](../db.lm2#L19801):**

```lm2
db\redis\hiredis\redisLibevCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-119)

Source: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fc3a4bc04700f739"></a>
## `redisLibevDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibevDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibevDelRead`](../db.lm2#L19806):**

```lm2
db\redis\hiredis\redisLibevDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-78)

Source: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fa768db5a9553699"></a>
## `redisLibevDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibevDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibevDelWrite`](../db.lm2#L19811):**

```lm2
db\redis\hiredis\redisLibevDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-100)

Source: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_8556d3d5c1bc4691"></a>
## `redisLibevReadEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `watcher` | `@EV_P__ev_io` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `revents` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static void redisLibevReadEvent ( EV_P_ ev_io * watcher , int revents )
```

**Native result:** `void`.

**Call shape [`redisLibevReadEvent`](../db.lm2#L18079):**

```lm2
db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-47)

Source: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_54cea881b9a358c0"></a>
## `redisLibevSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static void redisLibevSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisLibevSetTimeout`](../db.lm2#L18185):**

```lm2
db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-136)

Source: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d7e12583337ca943"></a>
## `redisLibevStopTimer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibevStopTimer ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibevStopTimer`](../db.lm2#L19816):**

```lm2
db\redis\hiredis\redisLibevStopTimer(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-111)

Source: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b3e309904b2c4613"></a>
## `redisLibevTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timer` | `@EV_P__ev_timer` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `revents` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static void redisLibevTimeout ( EV_P_ ev_timer * timer , int revents )
```

**Native result:** `void`.

**Call shape [`redisLibevTimeout`](../db.lm2#L18096):**

```lm2
db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-127)

Source: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_cd6cf4616ddb9db4"></a>
## `redisLibevWriteEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `watcher` | `@EV_P__ev_io` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `revents` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static void redisLibevWriteEvent ( EV_P_ ev_io * watcher , int revents )
```

**Native result:** `void`.

**Call shape [`redisLibevWriteEvent`](../db.lm2#L18085):**

```lm2
db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libev.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-57)

Source: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5c09ff19cea7bfc0"></a>
## `redisLibeventAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibeventAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibeventAddRead`](../db.lm2#L19821):**

```lm2
db\redis\hiredis\redisLibeventAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-106)

Source: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_af62d21f7f06c418"></a>
## `redisLibeventAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibeventAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibeventAddWrite`](../db.lm2#L19826):**

```lm2
db\redis\hiredis\redisLibeventAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-114)

Source: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c6e4e6e5477893e9"></a>
## `redisLibeventAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `base` | `@struct_event_base` | Host event-loop instance to which the asynchronous Redis connection is attached. † |

**LMX result type:** `int`.

```c
static int redisLibeventAttach ( redisAsyncContext * ac , struct event_base * base )
```

**Native result:** `int`.

**Call shape [`redisLibeventAttach`](../db.lm2#L18523):**

```lm2
db\redis\hiredis\redisLibeventAttach(input_ac input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-146)

Source: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c42ca7051f0207bf"></a>
## `redisLibeventCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibeventCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibeventCleanup`](../db.lm2#L19831):**

```lm2
db\redis\hiredis\redisLibeventCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-122)

Source: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bfd091d35727bf0c"></a>
## `redisLibeventDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibeventDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibeventDelRead`](../db.lm2#L19836):**

```lm2
db\redis\hiredis\redisLibeventDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-110)

Source: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_acc6f5d049aaac6a"></a>
## `redisLibeventDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibeventDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibeventDelWrite`](../db.lm2#L19841):**

```lm2
db\redis\hiredis\redisLibeventDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-118)

Source: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7ee98ea449cf96e8"></a>
## `redisLibeventDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@redisLibeventEvents` | Event-adapter object containing the Redis connection and its registered event sources. † |

```c
static void redisLibeventDestroy ( redisLibeventEvents * e )
```

**Native result:** `void`.

**Call shape [`redisLibeventDestroy`](../db.lm2#L20256):**

```lm2
db\redis\hiredis\redisLibeventDestroy(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-49)

Source: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6831c51d87ce20ec"></a>
## `redisLibeventHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `evutil_socket_t` | Socket descriptor used by the Redis connection or event adapter. † |
| `event` | `short` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |
| `arg` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisLibeventHandler ( evutil_socket_t fd , short event , void * arg )
```

**Native result:** `void`.

**Call shape [`redisLibeventHandler`](../db.lm2#L18036):**

```lm2
db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-53)

Source: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_11c24d239d2f500f"></a>
## `redisLibeventSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static void redisLibeventSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisLibeventSetTimeout`](../db.lm2#L18191):**

```lm2
db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-138)

Source: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f5c3504e33072eee"></a>
## `redisLibeventUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `flag` | `short` | Libevent read/write event flag whose registration is changed. † |
| `isRemove` | `int` | Whether to remove the selected event registration instead of adding it. † |

```c
static void redisLibeventUpdate ( void * privdata , short flag , int isRemove )
```

**Native result:** `void`.

**Call shape [`redisLibeventUpdate`](../db.lm2#L18146):**

```lm2
db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-82)

Source: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0fa11ede812434e4"></a>
## `redisLibhvAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibhvAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibhvAddRead`](../db.lm2#L19846):**

```lm2
db\redis\hiredis\redisLibhvAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-25)

Source: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6964d195f2d3ff73"></a>
## `redisLibhvAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibhvAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibhvAddWrite`](../db.lm2#L19851):**

```lm2
db\redis\hiredis\redisLibhvAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-35)

Source: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_512c7fb10db7b3e9"></a>
## `redisLibhvAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `loop` | `@hloop_t` | Host event-loop instance to which the asynchronous Redis connection is attached. † |

**LMX result type:** `int`.

```c
static int redisLibhvAttach ( redisAsyncContext * ac , hloop_t * loop )
```

**Native result:** `int`.

**Call shape [`redisLibhvAttach`](../db.lm2#L18405):**

```lm2
db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-87)

Source: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_182d170259738625"></a>
## `redisLibhvCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibhvCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibhvCleanup`](../db.lm2#L19856):**

```lm2
db\redis\hiredis\redisLibhvCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-45)

Source: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_7422f34038b6941d"></a>
## `redisLibhvDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibhvDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibhvDelRead`](../db.lm2#L19861):**

```lm2
db\redis\hiredis\redisLibhvDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-30)

Source: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a83fa4edba7662e2"></a>
## `redisLibhvDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibhvDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibhvDelWrite`](../db.lm2#L19866):**

```lm2
db\redis\hiredis\redisLibhvDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-40)

Source: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a68bcc66ed08af3e"></a>
## `redisLibhvHandleEvents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `io` | `@hio_t` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |

```c
static void redisLibhvHandleEvents ( hio_t * io )
```

**Native result:** `void`.

**Call shape [`redisLibhvHandleEvents`](../db.lm2#L20092):**

```lm2
db\redis\hiredis\redisLibhvHandleEvents(input_io)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-13)

Source: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_078c112a5b96652b"></a>
## `redisLibhvSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static void redisLibhvSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisLibhvSetTimeout`](../db.lm2#L18197):**

```lm2
db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-62)

Source: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f74289522acbe4c3"></a>
## `redisLibhvTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timer` | `@htimer_t` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |

```c
static void redisLibhvTimeout ( htimer_t * timer )
```

**Native result:** `void`.

**Call shape [`redisLibhvTimeout`](../db.lm2#L20112):**

```lm2
db\redis\hiredis\redisLibhvTimeout(input_timer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libhv.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-57)

Source: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_39983d8dd78b434c"></a>
## `redisLibsdeventAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibsdeventAddRead ( void * userdata )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventAddRead`](../db.lm2#L19976):**

```lm2
db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-66)

Source: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_757142c2eface892"></a>
## `redisLibsdeventAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibsdeventAddWrite ( void * userdata )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventAddWrite`](../db.lm2#L19981):**

```lm2
db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-94)

Source: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0213ccb5fa33199a"></a>
## `redisLibsdeventAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `event` | `@struct_sd_event` | Host event-loop instance to which the asynchronous Redis connection is attached. † |

**LMX result type:** `int`.

```c
static int redisLibsdeventAttach ( redisAsyncContext * ac , struct sd_event * event )
```

**Native result:** `int`.

**Call shape [`redisLibsdeventAttach`](../db.lm2#L18535):**

```lm2
db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-147)

Source: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a7ce0a505eccb1aa"></a>
## `redisLibsdeventCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibsdeventCleanup ( void * userdata )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventCleanup`](../db.lm2#L19986):**

```lm2
db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-122)

Source: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fc13878078c43c12"></a>
## `redisLibsdeventDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibsdeventDelRead ( void * userdata )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventDelRead`](../db.lm2#L19991):**

```lm2
db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-82)

Source: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bf028fa7dbefae66"></a>
## `redisLibsdeventDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibsdeventDelWrite ( void * userdata )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventDelWrite`](../db.lm2#L19996):**

```lm2
db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-110)

Source: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3eee01950962774b"></a>
## `redisLibsdeventDestroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@redisLibsdeventEvents` | Event-adapter object containing the Redis connection and its registered event sources. † |

```c
static void redisLibsdeventDestroy ( redisLibsdeventEvents * e )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventDestroy`](../db.lm2#L20265):**

```lm2
db\redis\hiredis\redisLibsdeventDestroy(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-20)

Source: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_47223b057b754518"></a>
## `redisLibsdeventHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@sd_event_source` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `fd` | `int` | Socket descriptor used by the Redis connection or event adapter. † |
| `event` | `uint32_t` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
static int redisLibsdeventHandler ( sd_event_source * s , int fd , uint32_t event , void * userdata )
```

**Native result:** `int`.

**Call shape [`redisLibsdeventHandler`](../db.lm2#L18946):**

```lm2
db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-39)

Source: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9ed609415ae2b81f"></a>
## `redisLibsdeventSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userdata` | `@` | Application-defined context associated with this operation or object. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static void redisLibsdeventSetTimeout ( void * userdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisLibsdeventSetTimeout`](../db.lm2#L18219):**

```lm2
db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-136)

Source: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_02bca6d5c05d6513"></a>
## `redisLibsdeventTimeoutHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@sd_event_source` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `usec` | `uint64_t` | Timer expiration timestamp in microseconds supplied by sd-event. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
static int redisLibsdeventTimeoutHandler ( sd_event_source * s , uint64_t usec , void * userdata )
```

**Native result:** `int`.

**Call shape [`redisLibsdeventTimeoutHandler`](../db.lm2#L18960):**

```lm2
db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libsdevent.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-31)

Source: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_11147d9c163b7a08"></a>
## `redisLibuvAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibuvAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibuvAddRead`](../db.lm2#L19871):**

```lm2
db\redis\hiredis\redisLibuvAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-30)

Source: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9ee686d3535eca00"></a>
## `redisLibuvAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibuvAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibuvAddWrite`](../db.lm2#L19876):**

```lm2
db\redis\hiredis\redisLibuvAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-56)

Source: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0903a6bfd11a53df"></a>
## `redisLibuvAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `loop` | `@uv_loop_t` | Host event-loop instance to which the asynchronous Redis connection is attached. † |

**LMX result type:** `int`.

```c
static int redisLibuvAttach ( redisAsyncContext * ac , uv_loop_t * loop )
```

**Native result:** `int`.

**Call shape [`redisLibuvAttach`](../db.lm2#L18547):**

```lm2
db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-141)

Source: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_876b7bc4111d9397"></a>
## `redisLibuvCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibuvCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibuvCleanup`](../db.lm2#L19881):**

```lm2
db\redis\hiredis\redisLibuvCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-130)

Source: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_19d5e8b55e0611ec"></a>
## `redisLibuvDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibuvDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibuvDelRead`](../db.lm2#L19886):**

```lm2
db\redis\hiredis\redisLibuvDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-43)

Source: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fc56578a3e0ac071"></a>
## `redisLibuvDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisLibuvDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisLibuvDelWrite`](../db.lm2#L19891):**

```lm2
db\redis\hiredis\redisLibuvDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-69)

Source: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_afd9b90c2c11f934"></a>
## `redisLibuvPoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@uv_poll_t` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `status` | `int` | libuv poll completion status; a negative value reports an event-loop error. † |
| `events` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static void redisLibuvPoll ( uv_poll_t * handle , int status , int events )
```

**Native result:** `void`.

**Call shape [`redisLibuvPoll`](../db.lm2#L19035):**

```lm2
db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-17)

Source: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2525806e8b941f68"></a>
## `redisLibuvSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static void redisLibuvSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisLibuvSetTimeout`](../db.lm2#L18203):**

```lm2
db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-114)

Source: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_51f37cf36ff3fa1f"></a>
## `redisLibuvTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timer` | `@uv_timer_t` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `status` | `int` | Legacy libuv timer callback status slot, ignored by this timeout handler. † |

```c
static void redisLibuvTimeout ( uv_timer_t * timer , int status )
```

**Native result:** `void`.

**Call shape [`redisLibuvTimeout`](../db.lm2#L19046):**

```lm2
db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libuv.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-105)

Source: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_93e33681b3af9750"></a>
## `redisMacOSAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisMacOSAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisMacOSAddRead`](../db.lm2#L19896):**

```lm2
db\redis\hiredis\redisMacOSAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-63)

Source: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2695bb2b37d2fcd6"></a>
## `redisMacOSAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisMacOSAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisMacOSAddWrite`](../db.lm2#L19901):**

```lm2
db\redis\hiredis\redisMacOSAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-73)

Source: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ba029d60e4b996f1"></a>
## `redisMacOSAsyncCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `CFSocketRef___unused` | Core Foundation socket callback slot, unused by this Redis adapter. † |
| `callbackType` | `CFSocketCallBackType` | Read-ready or write-ready callback kind selecting Redis event processing. † |
| `address` | `CFDataRef___unused` | Core Foundation peer-address callback slot, unused by this Redis adapter. † |
| `data` | `@const_void___unused` | Core Foundation callback data slot, unused by this Redis adapter. † |
| `info` | `@` | Redis asynchronous context attached to the Core Foundation socket callback. † |

```c
static void redisMacOSAsyncCallback ( CFSocketRef __unused s , CFSocketCallBackType callbackType , CFDataRef __unused address , const void __unused * data , void * info )
```

**Native result:** `void`.

**Call shape [`redisMacOSAsyncCallback`](../db.lm2#L17636):**

```lm2
db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-88)

Source: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_16f3d21c09ed15a4"></a>
## `redisMacOSAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `redisAsyncCtx` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `runLoop` | `CFRunLoopRef` | Host event-loop instance to which the asynchronous Redis connection is attached. † |

**LMX result type:** `int`.

```c
static int redisMacOSAttach ( redisAsyncContext * redisAsyncCtx , CFRunLoopRef runLoop )
```

**Native result:** `int`.

**Call shape [`redisMacOSAttach`](../db.lm2#L18367):**

```lm2
db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-105)

Source: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2a6f21834bd8d1de"></a>
## `redisMacOSCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisMacOSCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisMacOSCleanup`](../db.lm2#L19906):**

```lm2
db\redis\hiredis\redisMacOSCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-83)

Source: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c0622d992e302e6d"></a>
## `redisMacOSDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisMacOSDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisMacOSDelRead`](../db.lm2#L19911):**

```lm2
db\redis\hiredis\redisMacOSDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-68)

Source: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_cf81fd622f32f667"></a>
## `redisMacOSDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static void redisMacOSDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisMacOSDelWrite`](../db.lm2#L19916):**

```lm2
db\redis\hiredis\redisMacOSDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [macosx.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-78)

Source: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1ad03d3962b1d439"></a>
## `redisModuleAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleAddRead`](../db.lm2#L19921):**

```lm2
db\redis\hiredis\redisModuleAddRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-36)

Source: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9eb677e93dfe3e5e"></a>
## `redisModuleAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleAddWrite`](../db.lm2#L19926):**

```lm2
db\redis\hiredis\redisModuleAddWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-52)

Source: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0f05508d838d2e2"></a>
## `redisModuleAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `module_ctx` | `@RedisModuleCtx` | Host event-loop instance to which the asynchronous Redis connection is attached. † |

**LMX result type:** `int`.

```c
static inline int redisModuleAttach ( redisAsyncContext * ac , RedisModuleCtx * module_ctx )
```

**Native result:** `int`.

**Call shape [`redisModuleAttach`](../db.lm2#L18393):**

```lm2
db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-113)

Source: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_57cf7dc4da8adab9"></a>
## `redisModuleCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleCleanup`](../db.lm2#L19931):**

```lm2
db\redis\hiredis\redisModuleCleanup(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-76)

Source: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_512bbb171abeae85"></a>
## `redisModuleCompatibilityCheck`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
static inline int redisModuleCompatibilityCheck ( void )
```

Check if Redis version is compatible with the adapter.

**Native result:** `int`.

**Call shape [`redisModuleCompatibilityCheck`](../db.lm2#L19485):**

```lm2
db\redis\hiredis\redisModuleCompatibilityCheck()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [redismoduleapi.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-103)

Source: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_058c456774b376fc"></a>
## `redisModuleDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleDelRead`](../db.lm2#L19936):**

```lm2
db\redis\hiredis\redisModuleDelRead(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-44)

Source: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e1f7947ecaa73fd3"></a>
## `redisModuleDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleDelWrite`](../db.lm2#L19941):**

```lm2
db\redis\hiredis\redisModuleDelWrite(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-60)

Source: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6a2392adc836261a"></a>
## `redisModuleReadEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Socket descriptor used by the Redis connection or event adapter. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `mask` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static inline void redisModuleReadEvent ( int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape [`redisModuleReadEvent`](../db.lm2#L18061):**

```lm2
db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-20)

Source: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a9e5f631d07221ae"></a>
## `redisModuleSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static inline void redisModuleSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisModuleSetTimeout`](../db.lm2#L18209):**

```lm2
db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-92)

Source: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b45cf12e162eb917"></a>
## `redisModuleStopTimer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleStopTimer ( void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleStopTimer`](../db.lm2#L19946):**

```lm2
db\redis\hiredis\redisModuleStopTimer(input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-68)

Source: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5e9bf1dc624607b2"></a>
## `redisModuleTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@RedisModuleCtx` | Event-loop watcher, timer or dispatch context associated with the Redis connection. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |

```c
static inline void redisModuleTimeout ( RedisModuleCtx * ctx , void * privdata )
```

**Native result:** `void`.

**Call shape [`redisModuleTimeout`](../db.lm2#L18133):**

```lm2
db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-84)

Source: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1bceb9a0ad00e5ed"></a>
## `redisModuleWriteEvent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Socket descriptor used by the Redis connection or event adapter. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `mask` | `int` | Readiness/event bit mask reported by the host event loop for the Redis socket. † |

```c
static inline void redisModuleWriteEvent ( int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape [`redisModuleWriteEvent`](../db.lm2#L18068):**

```lm2
db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [redismoduleapi.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-28)

Source: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c8c1f4162486ba59"></a>
## `redisNetClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

```c
void redisNetClose ( redisContext * c )
```

**Native result:** `void`.

**Call shape [`redisNetClose`](../db.lm2#L20247):**

```lm2
db\redis\hiredis\redisNetClose(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-76)

Source: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_596f8725306fd670"></a>
## `redisNetRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `buf` | `@char` | Destination for raw bytes read from the Redis socket. † |
| `bufcap` | `size_t` | Capacity of the socket-read destination buffer in bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t redisNetRead ( redisContext * c , char * buf , size_t bufcap )
```

**Native result:** `ssize_t`.

**Call shape [`redisNetRead`](../db.lm2#L18737):**

```lm2
db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-83)

Source: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_34fec9fb989d494c"></a>
## `redisNetWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t redisNetWrite ( redisContext * c )
```

**Native result:** `ssize_t`.

**Call shape [`redisNetWrite`](../db.lm2#L20225):**

```lm2
db\redis\hiredis\redisNetWrite(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-105)

Source: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_43dd209abb78b890"></a>
## `redisPollAddRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisPollAddRead ( void * data )
```

**Native result:** `void`.

**Call shape [`redisPollAddRead`](../db.lm2#L19713):**

```lm2
db\redis\hiredis\redisPollAddRead(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-129)

Source: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b8ee4f1a9f53c0f8"></a>
## `redisPollAddWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisPollAddWrite ( void * data )
```

**Native result:** `void`.

**Call shape [`redisPollAddWrite`](../db.lm2#L19718):**

```lm2
db\redis\hiredis\redisPollAddWrite(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-139)

Source: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_da040babca26d447"></a>
## `redisPollAttach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

**LMX result type:** `int`.

```c
static int redisPollAttach ( redisAsyncContext * ac )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    /* Let *c leak for now... */
    printf("Error: %s\n", c->errstr);
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Call shape [`redisPollAttach`](../db.lm2#L20127):**

```lm2
db\redis\hiredis\redisPollAttach(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-166)

Source: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e473b63e32f63b44"></a>
## `redisPollCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisPollCleanup ( void * data )
```

**Native result:** `void`.

**Call shape [`redisPollCleanup`](../db.lm2#L19723):**

```lm2
db\redis\hiredis\redisPollCleanup(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-149)

Source: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9a7aa526e2cc8594"></a>
## `redisPollDelRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisPollDelRead ( void * data )
```

**Native result:** `void`.

**Call shape [`redisPollDelRead`](../db.lm2#L19728):**

```lm2
db\redis\hiredis\redisPollDelRead(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-134)

Source: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b4470f35adac0394"></a>
## `redisPollDelWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redisPollDelWrite ( void * data )
```

**Native result:** `void`.

**Call shape [`redisPollDelWrite`](../db.lm2#L19733):**

```lm2
db\redis\hiredis\redisPollDelWrite(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-144)

Source: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_747b5fe698787578"></a>
## `redisPollGetNow`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
static double redisPollGetNow ( void )
```

**Native result:** `double`.

**Call shape [`redisPollGetNow`](../db.lm2#L19461):**

```lm2
db\redis\hiredis\redisPollGetNow()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [poll.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-34)

Source: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2bfe5df84cc577d6"></a>
## `redisPollScheduleTimer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |
| `tv` | `struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

```c
static void redisPollScheduleTimer ( void * data , struct timeval tv )
```

**Native result:** `void`.

**Call shape [`redisPollScheduleTimer`](../db.lm2#L18175):**

```lm2
db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-159)

Source: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84c7c7d74a5b2376"></a>
## `redisPollTick`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `timeout` | `double` | Maximum event-poll wait in seconds. † |

**LMX result type:** `int`.

```c
static int redisPollTick ( redisAsyncContext * ac , double timeout )
```

Poll for io, handling any pending callbacks. The timeout argument can be positive to wait for a maximum given time for IO, zero to poll, or negative to wait forever

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    redisAsyncSetDisconnectCallback(c,disconnectCallback);
    redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
    redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
    while (!exit_loop)
    {
        redisPollTick(c, 0.1);
    }
    return 0;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Call shape [`redisPollTick`](../db.lm2#L18381):**

```lm2
db\redis\hiredis\redisPollTick(input_ac input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-52)

Source: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52) · [example-poll.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L59) · [poll.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/adapters/poll.h#L49)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_8e22746b40b4a3f1"></a>
## `redisPollTimevalToDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tv` | `@struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `double`.

```c
static double redisPollTimevalToDouble ( struct timeval * tv )
```

**Native result:** `double`.

**Call shape [`redisPollTimevalToDouble`](../db.lm2#L20314):**

```lm2
db\redis\hiredis\redisPollTimevalToDouble(input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [poll.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-28)

Source: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_24f2ad1183e3ec27"></a>
## `redisReaderCreate`

### Arguments

No arguments.

**LMX result type:** `@redisReader`.

```c
redisReader * redisReaderCreate ( void )
```

**Native result:** `redisReader *`.

**Call shape [`redisReaderCreate`](../db.lm2#L19493):**

```lm2
db\redis\hiredis\redisReaderCreate()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [hiredis.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-707)

Source: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisReaderCreate](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)


<a id="method-capi_b43120338b695dd9"></a>
## `redisReaderCreateWithFunctions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `@redisReplyObjectFunctions` | Reply-object constructor/destructor callbacks used by the RESP parser. † |

**LMX result type:** `@redisReader`.

```c
redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )
```

Public API for the protocol parser.

**Native result:** `redisReader *`.

**Call shape [`redisReaderCreateWithFunctions`](../db.lm2#L20285):**

```lm2
db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [read.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-736)

Source: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121) · [read.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/read.h#L120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c5165d3c00919540"></a>
## `redisReaderFeed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@redisReader` | Redis protocol reply parser and its input state. † |
| `buf` | `const_char_ptr` | Next block of RESP wire bytes to feed to the reply parser. † |
| `len` | `size_t` | Number of RESP bytes supplied to the reply parser. † |

**LMX result type:** `int`.

```c
int redisReaderFeed ( redisReader * r , const char * buf , size_t len )
```

**Native result:** `int`.

**Call shape [`redisReaderFeed`](../db.lm2#L18855):**

```lm2
db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [read.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-789)

Source: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_4d82c0eef00b0154"></a>
## `redisReaderFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@redisReader` | Redis protocol reply parser and its input state. † |

```c
void redisReaderFree ( redisReader * r )
```

**Native result:** `void`.

**Call shape [`redisReaderFree`](../db.lm2#L20274):**

```lm2
db\redis\hiredis\redisReaderFree(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [read.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-769)

Source: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_79e1f0601dcfe170"></a>
## `redisReaderGetReply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@redisReader` | Redis protocol reply parser and its input state. † |
| `reply` | `@@` | Receives the parsed Redis RESP reply object. † |

**LMX result type:** `int`.

```c
int redisReaderGetReply ( redisReader * r , void * * reply )
```

**Native result:** `int`.

**Call shape [`redisReaderGetReply`](../db.lm2#L18867):**

```lm2
db\redis\hiredis\redisReaderGetReply(input_r input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [read.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-820)

Source: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44152a5735857fa5"></a>
## `redisReconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisReconnect ( redisContext * c )
```

Reconnect the given context using the saved information.

This re-uses the exact same connect options as in the initial connection.
host, ip (or path), timeout and bind address are reused,
flags are used unmodified from the existing context.

Returns REDIS_OK on successful connect or REDIS_ERR otherwise.

**Native result:** `int`.

**Call shape [`redisReconnect`](../db.lm2#L20211):**

```lm2
db\redis\hiredis\redisReconnect(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-771)

Source: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisReconnect](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)


<a id="method-capi_568167b3f322b8d6"></a>
## `redisSSLContextGetError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `redisSSLContextError` | Redis TLS-context error code whose description is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * redisSSLContextGetError ( redisSSLContextError error )
```

Return the error message corresponding with the specified error code.

redisSSLContext helper context destruction.

**Native result:** `const char *`.

**Call shape [`redisSSLContextGetError`](../db.lm2#L19681):**

```lm2
db\redis\hiredis\redisSSLContextGetError(input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ssl.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-202)

Source: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102) · [hiredis_ssl.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L106) · [ssl.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis_ssl.h#L102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_689f3fd55904c3b9"></a>
## `redisSetPushCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `fn` | `@redisPushFn` | Handler for unsolicited RESP3 push messages from Redis. † |

**LMX result type:** `@redisPushFn`.

```c
redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )
```

Set a user provided RESP3 PUSH handler and return any old one set.

**Native result:** `redisPushFn *`.

**Call shape [`redisSetPushCallback`](../db.lm2#L18774):**

```lm2
db\redis\hiredis\redisSetPushCallback(input_c input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-972)

Source: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323) · [hiredis.c:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L971)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisSetPushCallback](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)


<a id="method-capi_45f0944409996f9b"></a>
## `redisSetTcpNoDelay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisSetTcpNoDelay ( redisContext * c )
```

**Native result:** `int`.

**Call shape [`redisSetTcpNoDelay`](../db.lm2#L20216):**

```lm2
db\redis\hiredis\redisSetTcpNoDelay(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [net.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-255)

Source: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fab36c0cf739fdb4"></a>
## `redisSetTcpUserTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `timeout` | `uint` | TCP user timeout in milliseconds for unacknowledged or unsent connection data. † |

**LMX result type:** `int`.

```c
int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

Set the socket option TCP_USER_TIMEOUT.

**Native result:** `int`.

**Call shape [`redisSetTcpUserTimeout`](../db.lm2#L18841):**

```lm2
db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-967)

Source: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327) · [hiredis.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L966)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisSetTcpUserTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)


<a id="method-capi_88032263b64c4a77"></a>
## `redisSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `tv` | `const_struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `int`.

```c
int redisSetTimeout ( redisContext * c , const struct timeval tv )
```

Set read/write timeout on a blocking socket.

**Native result:** `int`.

**Call shape [`redisSetTimeout`](../db.lm2#L18674):**

```lm2
db\redis\hiredis\redisSetTimeout(input_c input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-951)

Source: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324) · [hiredis.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.c#L950)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisSetTimeout](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)


<a id="method-capi_e21ced71d3f77542"></a>
## `redis_source_add_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `gpointer` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redis_source_add_read ( gpointer data )
```

**Native result:** `void`.

**Call shape [`redis_source_add_read`](../db.lm2#L17525):**

```lm2
db\redis\hiredis\redis_source_add_read(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-17)

Source: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_4add2314b4811bfb"></a>
## `redis_source_add_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `gpointer` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redis_source_add_write ( gpointer data )
```

**Native result:** `void`.

**Call shape [`redis_source_add_write`](../db.lm2#L17530):**

```lm2
db\redis\hiredis\redis_source_add_write(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-35)

Source: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d79dc39de175364d"></a>
## `redis_source_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source` | `@GSource` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

**LMX result type:** `gboolean`.

```c
static gboolean redis_source_check ( GSource * source )
```

**Native result:** `gboolean`.

**Call shape [`redis_source_check`](../db.lm2#L20016):**

```lm2
db\redis\hiredis\redis_source_check(input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-81)

Source: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_34b877c2c0ab18a9"></a>
## `redis_source_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `gpointer` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redis_source_cleanup ( gpointer data )
```

**Native result:** `void`.

**Call shape [`redis_source_cleanup`](../db.lm2#L17535):**

```lm2
db\redis\hiredis\redis_source_cleanup(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-53)

Source: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_41b5d1a93d1a3243"></a>
## `redis_source_del_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `gpointer` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redis_source_del_read ( gpointer data )
```

**Native result:** `void`.

**Call shape [`redis_source_del_read`](../db.lm2#L17540):**

```lm2
db\redis\hiredis\redis_source_del_read(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-26)

Source: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c447784ef3bbdf40"></a>
## `redis_source_del_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `gpointer` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redis_source_del_write ( gpointer data )
```

**Native result:** `void`.

**Call shape [`redis_source_del_write`](../db.lm2#L17545):**

```lm2
db\redis\hiredis\redis_source_del_write(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-44)

Source: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d6ba2717bf01f030"></a>
## `redis_source_dispatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source` | `@GSource` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |
| `callback` | `GSourceFunc` | GLib source callback passed through the event dispatch interface. † |
| `user_data` | `gpointer` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

**LMX result type:** `gboolean`.

```c
static gboolean redis_source_dispatch ( GSource * source , GSourceFunc callback , gpointer user_data )
```

**Native result:** `gboolean`.

**Call shape [`redis_source_dispatch`](../db.lm2#L18110):**

```lm2
db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-88)

Source: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_058192825da3ede6"></a>
## `redis_source_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source` | `@GSource` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |

```c
static void redis_source_finalize ( GSource * source )
```

**Native result:** `void`.

**Call shape [`redis_source_finalize`](../db.lm2#L20024):**

```lm2
db\redis\hiredis\redis_source_finalize(input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-112)

Source: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_ff9f3f142ed2ba79"></a>
## `redis_source_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

**LMX result type:** `@GSource`.

```c
static GSource * redis_source_new ( redisAsyncContext * ac )
```

**Native result:** `GSource *`.

**Call shape [`redis_source_new`](../db.lm2#L20136):**

```lm2
db\redis\hiredis\redis_source_new(input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-123)

Source: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_93d55d746da9d125"></a>
## `redis_source_prepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source` | `@GSource` | Redis event-adapter state used to find the connection and its read/write/timer registrations. † |
| `timeout_` | `@gint` | Receives the GLib polling timeout required by the Redis event source. † |

**LMX result type:** `gboolean`.

```c
static gboolean redis_source_prepare ( GSource * source , gint * timeout_ )
```

**Native result:** `gboolean`.

**Call shape [`redis_source_prepare`](../db.lm2#L18122):**

```lm2
db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [glib.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-72)

Source: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_dbfbe2817adb86ab"></a>
## `redisvAppendCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )
```

Write a command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

**Native result:** `int`.

**Call shape [`redisvAppendCommand`](../db.lm2#L18638):**

```lm2
db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1138)

Source: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvAppendCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)


<a id="method-capi_22af62533c2900ae"></a>
## `redisvAsyncCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )
```

Command functions for an async context. Write the command to the output buffer and register the provided callback.

**Native result:** `int`.

**Call shape [`redisvAsyncCommand`](../db.lm2#L18455):**

```lm2
db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [async.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-970)

Source: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143) · [async.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/async.h#L141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvAsyncCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)


<a id="method-capi_7574b3cb7b6069d2"></a>
## `redisvCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@`.

```c
void * redisvCommand ( redisContext * c , const char * format , va_list ap )
```

Issue a command to Redis. In a blocking context, it is identical to calling redisAppendCommand, followed by redisGetReply. The function will return NULL if there was an error in performing the request, otherwise it will return the reply. In a non-blocking context, it is identical to calling only redisAppendCommand and will always return NULL.

**Native result:** `void *`.

**Call shape [`redisvCommand`](../db.lm2#L18655):**

```lm2
db\redis\hiredis\redisvCommand(input_c input_format input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1211)

Source: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)


<a id="method-capi_1a0bf8e8a4c09416"></a>
## `redisvFormatCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@@char` | Receives the newly formatted Redis protocol command buffer. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int redisvFormatCommand ( char * * target , const char * format , va_list ap )
```

Functions to format a command according to the protocol.

**Native result:** `int`.

**Call shape [`redisvFormatCommand`](../db.lm2#L18896):**

```lm2
db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hiredis.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-323)

Source: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140) · [hiredis.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/hiredis.h#L139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: redisvFormatCommand](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)


<a id="method-capi_5ea7d1363dddcc81"></a>
## `sdsAllocPtr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `@`.

```c
void * sdsAllocPtr ( sds s )
```

Return the pointer of the actual SDS allocation (normally SDS strings are referenced by the start of the string buffer).

**Native result:** `void *`.

**Call shape [`sdsAllocPtr`](../db.lm2#L20379):**

```lm2
db\redis\hiredis\sdsAllocPtr(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-290)

Source: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsAllocPtr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)


<a id="method-capi_c372b436a49df255"></a>
## `sdsAllocSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
size_t sdsAllocSize ( sds s )
```

Return the total size of the allocation of the specifed sds string, including: 1) The sds header before the pointer. 2) The string. 3) The free buffer at the end if any. 4) The implicit null term.

**Native result:** `size_t`.

**Call shape [`sdsAllocSize`](../db.lm2#L20390):**

```lm2
db\redis\hiredis\sdsAllocSize(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-283)

Source: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsAllocSize](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)


<a id="method-capi_d65909a53c2109f9"></a>
## `sdsIncrLen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `incr` | `int` | Increase applied to the stored string length after writing bytes directly. † |

```c
void sdsIncrLen ( sds s , int incr )
```

Increment the sds length and decrements the left free space at the end of the string according to 'incr'. Also set the null term in the new end of the string.

This function is used in order to fix the string length after the
user calls sdsMakeRoomFor(), writes something after the end of
the current string, and finally needs to set the new length.

Note: it is possible to use a negative increment in order to
right-trim the string.

Usage example:

Using sdsIncrLen() and sdsMakeRoomFor() it is possible to mount the
following schema, to cat bytes coming from the kernel to the end of an
sds string without copying into an intermediate buffer:

oldlen = sdslen(s);
s = sdsMakeRoomFor(s, BUFFER_SIZE);
nread = read(fd, s+oldlen, BUFFER_SIZE);
... check for nread <= 0 and handle it ...
sdsIncrLen(s, nread);

**Native result:** `void`.

**Call shape [`sdsIncrLen`](../db.lm2#L19186):**

```lm2
db\redis\hiredis\sdsIncrLen(input_s input_incr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-317)

Source: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267) · [sds.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsIncrLen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)


<a id="method-capi_625857ea8da979dd"></a>
## `sdsMakeRoomFor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `addlen` | `size_t` | Additional byte capacity to reserve beyond the current string length. † |

**LMX result type:** `sds`.

```c
sds sdsMakeRoomFor ( sds s , size_t addlen )
```

Low level functions exposed to the user API

Enlarge the free space at the end of the sds string so that the caller
is sure that after calling this function can overwrite up to addlen
bytes after the end of the string, plus one more byte for nul term.

Note: this does not change the *length* of the sds string as returned
by sdslen(), but only the free buffer space we have.

**Native result:** `sds`.

**Call shape [`sdsMakeRoomFor`](../db.lm2#L19217):**

```lm2
db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-197)

Source: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265) · [sds.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266) · [sds.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L191) · [sds.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.h#L265)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsMakeRoomFor](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266)


<a id="method-capi_0e8553d2517efa63"></a>
## `sdsRemoveFreeSpace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `sds`.

```c
sds sdsRemoveFreeSpace ( sds s )
```

Reallocate the sds string so that it has no free space at the end. The contained string remains not altered, but next concatenation operations will require a reallocation.

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape [`sdsRemoveFreeSpace`](../db.lm2#L20368):**

```lm2
db\redis\hiredis\sdsRemoveFreeSpace(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-250)

Source: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsRemoveFreeSpace](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)


<a id="method-capi_3140008981a5ca51"></a>
## `sdsTest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argc` | `int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |
| `argv` | `char_ptr_array_parameter` | Array of strings to join into one SDS string. † |

**LMX result type:** `int`.

```c
int sdsTest ( int argc , char * argv [ ] )
```

**Native result:** `int`.

**Call shape [`sdsTest`](../db.lm2#L18048):**

```lm2
db\redis\hiredis\sdsTest(input_argc input_argv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsTest](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)


<a id="method-capi_cff81671f128a4bf"></a>
## `sds_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing allocation to resize or release. † |

```c
void sds_free ( void * ptr )
```

**Native result:** `void`.

**Call shape [`sds_free`](../db.lm2#L19959):**

```lm2
db\redis\hiredis\sds_free(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1116)

Source: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sds_free](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)


<a id="method-capi_1195bd3f70855df0"></a>
## `sds_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested byte size of each allocated block or element. † |

**LMX result type:** `@`.

```c
void * sds_malloc ( size_t size )
```

Export the allocator used by SDS to the program using SDS. Sometimes the program SDS is linked to, may use a different set of allocators, but may want to allocate or free things that SDS will respectively free or allocate.

Wrappers to the allocators used by SDS. Note that SDS will actually
just use the macros defined into sdsalloc.h in order to avoid to pay
the overhead of function calls. Here we define these wrappers only for
the programs SDS is linked to, if they want to touch the SDS internals
even if they use a different allocator.

**Native result:** `void *`.

**Call shape [`sds_malloc`](../db.lm2#L20455):**

```lm2
db\redis\hiredis\sds_malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1114)

Source: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272) · [sds.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276) · [sds.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1109) · [sds.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.h#L272)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sds_malloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276)


<a id="method-capi_d5f2eea9b536de88"></a>
## `sds_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing allocation to resize or release. † |
| `size` | `size_t` | Requested byte size of each allocated block or element. † |

**LMX result type:** `@`.

```c
void * sds_realloc ( void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape [`sds_realloc`](../db.lm2#L18164):**

```lm2
db\redis\hiredis\sds_realloc(input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1115)

Source: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sds_realloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)


<a id="method-capi_a07f1f7b78e3037c"></a>
## `sdsalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
static inline size_t sdsalloc ( const sds s )
```

sdsalloc() = sdsavail() + sdslen()

**Native result:** `size_t`.

**Call shape [`sdsalloc`](../db.lm2#L17346):**

```lm2
db\redis\hiredis\sdsalloc(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sds.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190)

Source: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)


<a id="method-capi_6f092252bab7e64b"></a>
## `sdsavail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
static inline size_t sdsavail ( const sds s )
```

**Native result:** `size_t`.

**Call shape [`sdsavail`](../db.lm2#L17351):**

```lm2
db\redis\hiredis\sdsavail(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sds.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114)

Source: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsavail](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)


<a id="method-capi_c663a12f3c6c3465"></a>
## `sdscat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const_char_ptr` | Source text/bytes used to initialize, append to or replace the SDS contents. † |

**LMX result type:** `sds`.

```c
sds sdscat ( sds s , const char * t )
```

Append the specified null termianted C string to the sds string 's'.

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape [`sdscat`](../db.lm2#L19072):**

```lm2
db\redis\hiredis\sdscat(input_s input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-396)

Source: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235) · [sds.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L392)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscat](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)


<a id="method-capi_ea1817eabf280a90"></a>
## `sdscatfmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `sds`.

```c
sds sdscatfmt ( sds s , char const * fmt , ... )
```

**Native result:** `sds`.

**Call form `sdscatfmt`:** variadic arguments require a finite typed specialization

**C implementation:** [sds.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-584)

Source: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatfmt](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)


<a id="method-capi_770021b9490020c8"></a>
## `sdscatlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const_void_ptr` | Source text/bytes used to initialize, append to or replace the SDS contents. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdscatlen ( sds s , const void * t , size_t len )
```

Append the specified binary-safe string pointed by 't' of 'len' bytes to the end of the specified sds string 's'.

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape [`sdscatlen`](../db.lm2#L19173):**

```lm2
db\redis\hiredis\sdscatlen(input_s input_t input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-381)

Source: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234) · [sds.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L376)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)


<a id="method-capi_22804c7b2d8d47ab"></a>
## `sdscatprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `sds`.

```c
sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `sds`.

**Call form `sdscatprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [sds.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-559)

Source: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)


<a id="method-capi_15a8ebc275173bed"></a>
## `sdscatrepr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `p` | `const_char_ptr` | Source bytes to append using an escaped printable representation. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdscatrepr ( sds s , const char * p , size_t len )
```

Append to the sds string "s" an escaped string representation where all the non-printable characters (tested with isprint()) are turned into escapes in the form "\n\r\a...." or "\x<hex-number>".

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape [`sdscatrepr`](../db.lm2#L19114):**

```lm2
db\redis\hiredis\sdscatrepr(input_s input_p input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-875)

Source: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259) · [sds.c:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L869)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatrepr](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)


<a id="method-capi_1219456f18aa2970"></a>
## `sdscatsds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const_sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `sds`.

```c
sds sdscatsds ( sds s , const sds t )
```

Append the specified sds 't' to the existing sds 's'.

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape [`sdscatsds`](../db.lm2#L19157):**

```lm2
db\redis\hiredis\sdscatsds(input_s input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-404)

Source: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)


<a id="method-capi_36effcd5d7e6769b"></a>
## `sdscatvprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `sds`.

```c
sds sdscatvprintf ( sds s , const char * fmt , va_list ap )
```

Like sdscatprintf() but gets va_list instead of being variadic.

**Native result:** `sds`.

**Call shape [`sdscatvprintf`](../db.lm2#L19144):**

```lm2
db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-506)

Source: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscatvprintf](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)


<a id="method-capi_904e39db26b10c4f"></a>
## `sdsclear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdsclear ( sds s )
```

Modify an sds string in-place to make it empty (zero length). However all the existing buffer is not discarded but set as free space so that next append operations will not require allocations up to the number of bytes previously available.

**Native result:** `void`.

**Call shape [`sdsclear`](../db.lm2#L20401):**

```lm2
db\redis\hiredis\sdsclear(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-186)

Source: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsclear](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)


<a id="method-capi_eb5f7451e448fa2e"></a>
## `sdscmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_sds` | Redis dynamic string containing character data and a stored length. † |
| `s2` | `const_sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `int`.

```c
int sdscmp ( const sds s1 , const sds s2 )
```

Compare two sds strings s1 and s2 with memcmp().

**Result:** positive if s1 > s2.
negative if s1 < s2.
0 if s1 and s2 are exactly the same binary string.

If two strings share exactly the same prefix, but one of the two has
additional characters, the longer string is considered to be greater than
the smaller one.

**Call shape [`sdscmp`](../db.lm2#L17326):**

```lm2
db\redis\hiredis\sdscmp(input_s1 input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-784)

Source: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscmp](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)


<a id="method-capi_b4ce178c3dd22948"></a>
## `sdscpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const_char_ptr` | Source text/bytes used to initialize, append to or replace the SDS contents. † |

**LMX result type:** `sds`.

```c
sds sdscpy ( sds s , const char * t )
```

Like sdscpylen() but 't' must be a null-terminated string so that the length of the string is obtained with strlen().

**Native result:** `sds`.

**Call shape [`sdscpy`](../db.lm2#L19080):**

```lm2
db\redis\hiredis\sdscpy(input_s input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-423)

Source: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238) · [sds.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscpy](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)


<a id="method-capi_208fff52ff97d2c0"></a>
## `sdscpylen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const_char_ptr` | Source text/bytes used to initialize, append to or replace the SDS contents. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdscpylen ( sds s , const char * t , size_t len )
```

Destructively modify the sds string 's' to hold the specified binary safe string pointed by 't' of length 'len' bytes.

**Native result:** `sds`.

**Call shape [`sdscpylen`](../db.lm2#L19129):**

```lm2
db\redis\hiredis\sdscpylen(input_s input_t input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-410)

Source: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237) · [sds.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdscpylen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)


<a id="method-capi_2573fd0ba47db05c"></a>
## `sdsdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `sds`.

```c
sds sdsdup ( const sds s )
```

Duplicate an sds string.

**Native result:** `sds`.

**Call shape [`sdsdup`](../db.lm2#L17336):**

```lm2
db\redis\hiredis\sdsdup(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-153)

Source: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsdup](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)


<a id="method-capi_71b9a254666d4ec2"></a>
## `sdsempty`

### Arguments

No arguments.

**LMX result type:** `sds`.

```c
sds sdsempty ( void )
```

Create an empty (zero length) sds string. Even in this case the string always has an implicit null term.

**Native result:** `sds`.

**Call shape [`sdsempty`](../db.lm2#L19502):**

```lm2
db\redis\hiredis\sdsempty()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [sds.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-142)

Source: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsempty](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)


<a id="method-capi_571e7a3d75625160"></a>
## `sdsfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdsfree ( sds s )
```

Free an sds string. No operation is performed if 's' is NULL.

**Native result:** `void`.

**Call shape [`sdsfree`](../db.lm2#L20407):**

```lm2
db\redis\hiredis\sdsfree(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-158)

Source: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsfree](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)


<a id="method-capi_6070977ddb5dcee7"></a>
## `sdsfreesplitres`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tokens` | `@sds` | Redis dynamic string containing character data and a stored length. † |
| `count` | `int` | Number of strings in the split result, read for freeing or returned by splitting. † |

```c
void sdsfreesplitres ( sds * tokens , int count )
```

Free the result returned by sdssplitlen(), or do nothing if 'tokens' is NULL.

**Native result:** `void`.

**Call shape [`sdsfreesplitres`](../db.lm2#L18972):**

```lm2
db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-862)

Source: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255) · [sds.c:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsfreesplitres](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)


<a id="method-capi_7bc95fdc5e030697"></a>
## `sdsfromlonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `longlong` | Signed integer value to render as decimal text. † |

**LMX result type:** `sds`.

```c
sds sdsfromlonglong ( long long value )
```

Create an sds string from a long long value. It is much faster than:

sdscatprintf(sdsempty(),"%lld\n", value);

**Native result:** `sds`.

**Call shape [`sdsfromlonglong`](../db.lm2#L17619):**

```lm2
db\redis\hiredis\sdsfromlonglong(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-498)

Source: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258) · [sds.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L494)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsfromlonglong](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)


<a id="method-capi_e28f98ce51d45b5a"></a>
## `sdsgrowzero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdsgrowzero ( sds s , size_t len )
```

Grow the sds to have the specified length. Bytes that were not part of the original length of the sds will be set to zero.

if the specified length is smaller than the current length, no operation
is performed.

**Native result:** `sds`.

**Call shape [`sdsgrowzero`](../db.lm2#L19240):**

```lm2
db\redis\hiredis\sdsgrowzero(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-363)

Source: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233) · [sds.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L358)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsgrowzero](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)


<a id="method-capi_ac4646f1a3f022cb"></a>
## `sdsinclen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `inc` | `size_t` | Increase applied to the stored string length after writing bytes directly. † |

```c
static inline void sdsinclen ( sds s , size_t inc )
```

**Native result:** `void`.

**Call shape [`sdsinclen`](../db.lm2#L19227):**

```lm2
db\redis\hiredis\sdsinclen(input_s input_inc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sds.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164)

Source: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsinclen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)


<a id="method-capi_62cc635fee6ac47e"></a>
## `sdsjoin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `@@char` | Array of strings to join into one SDS string. † |
| `argc` | `int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |
| `sep` | `@char` | Separator text inserted between strings or used to split the source text. † |

**LMX result type:** `sds`.

```c
sds sdsjoin ( char * * argv , int argc , char * sep )
```

Join an array of C strings using the specified separator (also a C string). Returns the result as an sds string.

**Native result:** `sds`.

**Call shape [`sdsjoin`](../db.lm2#L18930):**

```lm2
db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1086)

Source: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262) · [sds.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1084)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsjoin](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)


<a id="method-capi_1aeb3ac667375cb6"></a>
## `sdsjoinsds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `@sds` | Redis dynamic string containing character data and a stored length. † |
| `argc` | `int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |
| `sep` | `const_char_ptr` | Separator text inserted between strings or used to split the source text. † |
| `seplen` | `size_t` | Length or extent of the data referenced by `sep`. † |

**LMX result type:** `sds`.

```c
sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )
```

Like sdsjoin, but joins an array of SDS strings.

**Native result:** `sds`.

**Call shape [`sdsjoinsds`](../db.lm2#L19008):**

```lm2
db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1098)

Source: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263) · [sds.c:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1097)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsjoinsds](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)


<a id="method-capi_7c33f7f035161c35"></a>
## `sdslen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
static inline size_t sdslen ( const sds s )
```

**Native result:** `size_t`.

**Call shape [`sdslen`](../db.lm2#L17356):**

```lm2
db\redis\hiredis\sdslen(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sds.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97)

Source: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdslen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)


<a id="method-capi_cb6a6d6763f47f98"></a>
## `sdsmapchars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `from` | `const_char_ptr` | Parallel source/replacement character table for in-place character mapping. † |
| `to` | `const_char_ptr` | Parallel source/replacement character table for in-place character mapping. † |
| `setlen` | `size_t` | Number of character mappings in the parallel from/to tables. † |

**LMX result type:** `sds`.

```c
sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )
```

Modify the string substituting all the occurrences of the set of characters specified in the 'from' string to the corresponding character in the 'to' array.

For instance: sdsmapchars(mystring, "ho", "01", 2)
will have the effect of turning the string "hello" into "0ell1".

The function returns the sds string pointer, that is always the same
as the input pointer since no resize is needed.

**Native result:** `sds`.

**Call shape [`sdsmapchars`](../db.lm2#L19098):**

```lm2
db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1070)

Source: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261) · [sds.c:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L1061)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsmapchars](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)


<a id="method-capi_de12b44eb4bf15d6"></a>
## `sdsnew`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `init` | `const_char_ptr` | Source text/bytes used to initialize, append to or replace the SDS contents. † |

**LMX result type:** `sds`.

```c
sds sdsnew ( const char * init )
```

Create a new sds string starting from a null terminated C string.

**Native result:** `sds`.

**Call shape [`sdsnew`](../db.lm2#L17258):**

```lm2
db\redis\hiredis\sdsnew(input_init)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-147)

Source: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229) · [sds.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsnew](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)


<a id="method-capi_de7fa1cce642e54b"></a>
## `sdsnewlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `init` | `const_void_ptr` | Source text/bytes used to initialize, append to or replace the SDS contents. † |
| `initlen` | `size_t` | Length or extent of the data referenced by `init`. † |

**LMX result type:** `sds`.

```c
sds sdsnewlen ( const void * init , size_t initlen )
```

Create a new sds string with the content specified by the 'init' pointer and 'initlen'. If NULL is used for 'init' the string is initialized with zero bytes.

The string is always null-terminated (all the sds strings are, always) so
even if you create an sds string with:

mystring = sdsnewlen("abc",3);

You can print the string with printf() as there is an implicit \0 at the
end of the string. However the string is binary safe and can contain
\0 characters in the middle, as the length is stored in the sds header.

**Native result:** `sds`.

**Call shape [`sdsnewlen`](../db.lm2#L18023):**

```lm2
db\redis\hiredis\sdsnewlen(input_init input_initlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-83)

Source: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228) · [sds.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsnewlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)


<a id="method-capi_89268329fd5df91a"></a>
## `sdsrange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `start` | `native_ssize_t` | Inclusive start/end index of the retained substring; negative indices count from the end. † |
| `end` | `native_ssize_t` | Inclusive start/end index of the retained substring; negative indices count from the end. † |

**LMX result type:** `int`.

```c
int sdsrange ( sds s , ssize_t start , ssize_t end )
```

Turn the string into a smaller (or equal) string containing only the substring specified by the 'start' and 'end' indexes.

start and end can be negative, where -1 means the last character of the
string, -2 the penultimate character, and so forth.

The interval is inclusive, so the start and end characters will be part
of the resulting string.

The string is modified in-place.

**Result:** -1 (error) if sdslen(s) is larger than maximum positive ssize_t value.
0 on success.

Example:

s = sdsnew("Hello World");
sdsrange(s,1,-1); => "ello World"

**Call shape [`sdsrange`](../db.lm2#L19204):**

```lm2
db\redis\hiredis\sdsrange(input_s input_start input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-729)

Source: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250) · [sds.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsrange](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)


<a id="method-capi_b8a0ebd788edd852"></a>
## `sdssetalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `newlen` | `size_t` | New stored length or allocation capacity, selected by the SDS metadata operation. † |

```c
static inline void sdssetalloc ( sds s , size_t newlen )
```

**Native result:** `void`.

**Call shape [`sdssetalloc`](../db.lm2#L19250):**

```lm2
db\redis\hiredis\sdssetalloc(input_s input_newlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sds.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207)

Source: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssetalloc](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)


<a id="method-capi_1ef63e9b3ad0032a"></a>
## `sdssetlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `newlen` | `size_t` | New stored length or allocation capacity, selected by the SDS metadata operation. † |

```c
static inline void sdssetlen ( sds s , size_t newlen )
```

**Native result:** `void`.

**Call shape [`sdssetlen`](../db.lm2#L19256):**

```lm2
db\redis\hiredis\sdssetlen(input_s input_newlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sds.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140)

Source: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssetlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)


<a id="method-capi_9ecdf24d0dd115d4"></a>
## `sdssplitargs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `line` | `const_char_ptr` | Command-like text to tokenize into an argument vector, honoring quotes and escapes. † |
| `argc` | `@int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |

**LMX result type:** `@sds`.

```c
sds * sdssplitargs ( const char * line , int * argc )
```

Split a line into arguments, where every argument can be in the following programming-language REPL-alike form:

foo bar "newline are supported\n" and "\xff\x00otherstuff"

The number of arguments is stored into *argc, and an array
of sds is returned.

The caller should free the resulting array of sds strings with
sdsfreesplitres().

Note that sdscatrepr() is able to convert back a string into
a quoted string in the same format sdssplitargs() is able to parse.

The function returns the allocated tokens on success, even when the
input string is empty, or NULL if the input contains unbalanced
quotes or closed quotes followed by non space characters
as in: "foo"bar or "foo'

**Native result:** `sds *`.

**Call shape [`sdssplitargs`](../db.lm2#L17996):**

```lm2
db\redis\hiredis\sdssplitargs(input_line input_argc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-943)

Source: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260) · [sds.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L924)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssplitargs](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)


<a id="method-capi_0b17891cf6ecd908"></a>
## `sdssplitlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Source text to split into substrings. † |
| `len` | `int` | Byte length of the source text or requested resulting string size. † |
| `sep` | `const_char_ptr` | Separator text inserted between strings or used to split the source text. † |
| `seplen` | `int` | Length or extent of the data referenced by `sep`. † |
| `count` | `@int` | Number of strings in the split result, read for freeing or returned by splitting. † |

**LMX result type:** `@sds`.

```c
sds * sdssplitlen ( const char * s , int len , const char * sep , int seplen , int * count )
```

Split 's' with separator in 'sep'. An array of sds strings is returned. *count will be set by reference to the number of tokens returned.

On out of memory, zero length string, zero length
separator, NULL is returned.

Note that 'sep' is able to split a string using
a multi-character separator. For example
sdssplit("foo_-_bar","_-_"); will return two
elements "foo" and "bar".

This version of the function is binary-safe but
requires length arguments. sdssplit() is just the
same function but for zero-terminated strings.

**Native result:** `sds *`.

**Call shape [`sdssplitlen`](../db.lm2#L17969):**

```lm2
db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-812)

Source: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254) · [sds.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L796)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdssplitlen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)


<a id="method-capi_dcd2fb8040cfc31d"></a>
## `sdstolower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdstolower ( sds s )
```

Apply tolower() to every character of the sds string 's'.

**Native result:** `void`.

**Call shape [`sdstolower`](../db.lm2#L20413):**

```lm2
db\redis\hiredis\sdstolower(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-760)

Source: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdstolower](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)


<a id="method-capi_6c891d56da70276e"></a>
## `sdstoupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdstoupper ( sds s )
```

Apply toupper() to every character of the sds string 's'.

**Native result:** `void`.

**Call shape [`sdstoupper`](../db.lm2#L20419):**

```lm2
db\redis\hiredis\sdstoupper(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-767)

Source: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdstoupper](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)


<a id="method-capi_0b44087a60a6b5ad"></a>
## `sdstrim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `cset` | `const_char_ptr` | Set of characters to remove from both ends of the string. † |

**LMX result type:** `sds`.

```c
sds sdstrim ( sds s , const char * cset )
```

Remove the part of the string from left and from right composed just of contiguous characters found in 'cset', that is a null terminted C string.

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

Example:

s = sdsnew("AA...AA.a.aa.aHelloWorld     :::");
s = sdstrim(s,"Aa. :");
printf("%s\n", s);

Output will be just "Hello World".

**Native result:** `sds`.

**Call shape [`sdstrim`](../db.lm2#L19060):**

```lm2
db\redis\hiredis\sdstrim(input_s input_cset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-694)

Source: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249) · [sds.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sds.c#L680)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdstrim](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)


<a id="method-capi_945373c122e9a167"></a>
## `sdsupdatelen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdsupdatelen ( sds s )
```

Set the sds string length to the length as obtained with strlen(), so considering as content only up to the first null term character.

This function is useful when the sds string is hacked manually in some
way, like in the following example:

s = sdsnew("foobar");
s[2] = '\0';
sdsupdatelen(s);
printf("%d\n", sdslen(s));

The output will be "2", but if we comment out the call to sdsupdatelen()
the output will be "6" as the string was modified but the logical length
remains 6 bytes.

**Native result:** `void`.

**Call shape [`sdsupdatelen`](../db.lm2#L20426):**

```lm2
db\redis\hiredis\sdsupdatelen(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sds.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-177)

Source: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis: sdsupdatelen](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)


<a id="method-capi_d8ac9ee770ed0bec"></a>
## `win32_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `addr` | `@const_struct_sockaddr` | Local socket address to bind. † |
| `addrlen` | `socklen_t` | Length or extent of the data referenced by `addr`. † |

**LMX result type:** `int`.

```c
int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Call shape [`win32_bind`](../db.lm2#L17730):**

```lm2
db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-171)

Source: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_a7762eb72fa5f09e"></a>
## `win32_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |

**LMX result type:** `int`.

```c
int win32_close ( SOCKET fd )
```

**Native result:** `int`.

**Call shape [`win32_close`](../db.lm2#L17237):**

```lm2
db\redis\hiredis\win32_close(input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-240)

Source: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0e6b308cc80313b5"></a>
## `win32_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `addr` | `@const_struct_sockaddr` | Remote socket address to connect to. † |
| `addrlen` | `socklen_t` | Length or extent of the data referenced by `addr`. † |

**LMX result type:** `int`.

```c
int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Call shape [`win32_connect`](../db.lm2#L17737):**

```lm2
db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-177)

Source: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5720252c7608f449"></a>
## `win32_freeaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@struct_addrinfo` | Resolved socket-address list to release. † |

```c
void win32_freeaddrinfo ( struct addrinfo * res )
```

**Native result:** `void`.

**Call shape [`win32_freeaddrinfo`](../db.lm2#L20304):**

```lm2
db\redis\hiredis\win32_freeaddrinfo(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-149)

Source: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6a67ff95e916f58c"></a>
## `win32_gai_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errcode` | `int` | Address-resolution error code whose message is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * win32_gai_strerror ( int errcode )
```

**Native result:** `const char *`.

**Call shape [`win32_gai_strerror`](../db.lm2#L17608):**

```lm2
db\redis\hiredis\win32_gai_strerror(input_errcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-134)

Source: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5101ecdadc8fa69f"></a>
## `win32_getaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `const_char_ptr` | Host name or textual address to resolve. † |
| `service` | `const_char_ptr` | Service name or numeric port text to combine with the resolved address. † |
| `hints` | `@const_struct_addrinfo` | Constraints on returned addresses: family, socket type, protocol and lookup flags. † |
| `res` | `@@struct_addrinfo` | Receives the linked list of matching socket addresses and protocol information. † |

**LMX result type:** `int`.

```c
int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )
```

Emulate the parts of the BSD socket API that we need (override the winsock signatures).

**Native result:** `int`.

**Call shape [`win32_getaddrinfo`](../db.lm2#L17789):**

```lm2
db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-115)

Source: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60) · [sockcompat.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hiredis/sockcompat.h#L59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3b181a98bef1d52c"></a>
## `win32_getsockopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `level` | `int` | Protocol layer at which the socket option is interpreted. † |
| `optname` | `int` | Identifier of the socket option being queried or configured. † |
| `optval` | `@` | Destination receiving the selected socket-option value. † |
| `optlen` | `@socklen_t` | On entry, capacity of option storage in bytes; receives the returned option length. † |

**LMX result type:** `int`.

```c
int win32_getsockopt ( SOCKET sockfd , int level , int optname , void * optval , socklen_t * optlen )
```

**Native result:** `int`.

**Call shape [`win32_getsockopt`](../db.lm2#L17700):**

```lm2
db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-198)

Source: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c7627eb20901d8dc"></a>
## `win32_ioctl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `request` | `ulong` | Winsock I/O-control request selecting the socket setting. † |
| `argp` | `@ulong` | Command-specific socket-control value read or written according to request. † |

**LMX result type:** `int`.

```c
int win32_ioctl ( SOCKET fd , unsigned long request , unsigned long * argp )
```

**Native result:** `int`.

**Call shape [`win32_ioctl`](../db.lm2#L17751):**

```lm2
db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-165)

Source: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0ef10083ac492e03"></a>
## `win32_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fds` | `@struct_pollfd` | Socket descriptor array with requested events and returned readiness flags. † |
| `nfds` | `nfds_t` | Number of entries in `fds`. † |
| `timeout` | `int` | Maximum polling wait in milliseconds, using the platform negative value for an indefinite wait. † |

**LMX result type:** `int`.

```c
int win32_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Native result:** `int`.

**Call shape [`win32_poll`](../db.lm2#L19022):**

```lm2
db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-258)

Source: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fec60fdb93692e5e"></a>
## `win32_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `buf` | `@` | Destination memory for bytes received from the socket; vector forms contain the destination segments. † |
| `len` | `size_t` | Maximum number of received bytes to store in the destination buffer. † |
| `flags` | `int` | Socket message flags controlling this receive/send operation, such as peeking or nonblocking handling where supported. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t win32_recv ( SOCKET sockfd , void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`win32_recv`](../db.lm2#L17716):**

```lm2
db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-246)

Source: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6cafc390fc89a60a"></a>
## `win32_redisKeepAlive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Winsock socket on which TCP keepalive is configured. † |
| `interval_ms` | `int` | TCP keepalive idle time and subsequent probe interval, both set to this number of milliseconds. † |

**LMX result type:** `int`.

```c
int win32_redisKeepAlive ( SOCKET sockfd , int interval_ms )
```

**Native result:** `int`.

**Call shape [`win32_redisKeepAlive`](../db.lm2#L17664):**

```lm2
db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-264)

Source: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3494eb43032b7283"></a>
## `win32_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `buf` | `const_void_ptr` | Source bytes to transmit through the socket; vector forms contain the source segments. † |
| `len` | `size_t` | Number of source bytes to transmit. † |
| `flags` | `int` | Socket message flags controlling this receive/send operation, such as peeking or nonblocking handling where supported. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`win32_send`](../db.lm2#L17652):**

```lm2
db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-252)

Source: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_397aa8afc2818807"></a>
## `win32_setsockopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `level` | `int` | Protocol layer at which the socket option is interpreted. † |
| `optname` | `int` | Identifier of the socket option being queried or configured. † |
| `optval` | `const_void_ptr` | New value for the selected socket option. † |
| `optlen` | `socklen_t` | Size of the supplied socket-option value in bytes. † |

**LMX result type:** `int`.

```c
int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )
```

**Native result:** `int`.

**Call shape [`win32_setsockopt`](../db.lm2#L17682):**

```lm2
db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-227)

Source: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_65f8b3864284898b"></a>
## `win32_socket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `domain` | `int` | Address family for the new socket, such as IPv4 or IPv6. † |
| `type` | `int` | Socket communication type, such as stream or datagram. † |
| `protocol` | `int` | Protocol number selecting the transport within the chosen socket family/type. † |

**LMX result type:** `SOCKET`.

```c
SOCKET win32_socket ( int domain , int type , int protocol )
```

**Native result:** `SOCKET`.

**Call shape [`win32_socket`](../db.lm2#L17599):**

```lm2
db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sockcompat.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-153)

Source: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)
