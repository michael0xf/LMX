# databases:hiredis — method reference

Pinned source version: `v1.5.1`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `redisFormatSdsCommandArgv`

Prepare a Redis command consisting of the single word `PING`. Supply one string pointer in `words`, the value 4 in `lengths` and a null pointer slot for the output.

```lm2
PingLength:
    @db\redis\hiredis\sds: command
    const: @@char: words
    const: @size_t: lengths
    return: longlong
    run:
        int: count := 1
        return: db\redis\hiredis\redisFormatSdsCommandArgv(command count words lengths)
```

The length fields and line breaks bring the command to 14 bytes. Release the string with `redisFreeSdsCommand` when finished.

[`redisFormatSdsCommandArgv`](#method-capi_4a84191e1a0e863d)

## Practical examples

- [Parse a Redis reply in chunks](#scenario-more_data_hiredis_resp)

## Function examples

[`dictGenHashFunction`](#worked-capi_b61fc4bffd70b419) · [`ffc_from_chars_float`](#worked-capi_84adb41ef766db8e) · [`ffc_parse_json_number`](#worked-capi_2ad69eaf16e0f6e6) · [`hiredisSetAllocators`](#worked-capi_1deb0c51eaec7ca4)

[`redisAsyncConnectWithOptions`](#worked-capi_6ec48896532c5ceb) · [`redisBufferRead`](#worked-capi_0105c75108213bcd) · [`redisBufferWrite`](#worked-capi_a52bcefafbc2c14e) · [`redisFreeSdsCommand`](#worked-capi_4b805eb7ae50ca2a)

[`redisLibevAttach`](#worked-capi_d697c81ed25abb1d) · [`redisPollGetNow`](#worked-capi_747b5fe698787578) · [`redisReaderCreateWithFunctions`](#worked-capi_b43120338b695dd9) · [`redisReconnect`](#worked-capi_44152a5735857fa5)

[`redisSSLContextGetError`](#worked-capi_568167b3f322b8d6) · [`sdsAllocSize`](#worked-capi_c372b436a49df255)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_cafc2c3b84540eff"></a>
## `c99_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `size` | `size_t` | Capacity of the formatted-output buffer in bytes, including terminator space. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )
```

**Native result:** `int`.

**Call form `c99_snprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [win32.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-38) · [LMX description: databases_hiredis.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-113)

Source: [win32.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-38) · [LMX description: databases_hiredis.lmx:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45d67b73f59a1b65"></a>
## `c99_vsnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `size` | `size_t` | Capacity of the formatted-output buffer in bytes, including terminator space. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )
```

**Native result:** `int`.

**Call shape [`c99_vsnprintf`](../db.lm2#L17906):**

```lm2
db\redis\hiredis\c99_vsnprintf(input_str input_size input_format input_ap)
```

**Implementation in header:** [win32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-26) · [LMX adapter: db.lm2:17895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17895)

Source: [win32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fwin32.h&lang=en#line-26) · [LMX adapter: db.lm2:17895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17895)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6c985de3d60a1217"></a>
## `dictAdd`

Add an element to the target hash table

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

**Native result:** `int`.

**Call shape [`dictAdd`](../db.lm2#L17970):**

```lm2
db\redis\hiredis\dictAdd(input_ht input_key input_val)
```

**C implementation:** [dict.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-141)

Source: [dict.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-140) · [dict.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-117) · [LMX adapter: db.lm2:17960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17960) · [dict.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b88b58751d0c0b8d"></a>
## `dictCreate`

Create a new hash table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `@dictType` | Dictionary operation table defining hashing, key comparison and key/value lifetime handling. † |
| `privDataPtr` | `@` | Application context passed to dictionary operation callbacks. † |

**LMX result type:** `@dict`.

```c
static dict * dictCreate ( dictType * type , void * privDataPtr )
```

**Native result:** `dict *`.

**Call shape [`dictCreate`](../db.lm2#L17931):**

```lm2
db\redis\hiredis\dictCreate(input_type input_privDataPtr)
```

**C implementation:** [dict.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-74)

Source: [dict.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-73) · [dict.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-115) · [LMX adapter: db.lm2:17922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17922) · [dict.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84f36d21d82a24e4"></a>
## `dictDelete`

Search and remove an element

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `key` | `const: @` | Dictionary key to insert, locate, replace or remove. † |

**LMX result type:** `int`.

```c
static int dictDelete ( dict * ht , const void * key )
```

**Native result:** `int`.

**Call shape [`dictDelete`](../db.lm2#L17944):**

```lm2
db\redis\hiredis\dictDelete(input_ht input_key)
```

**C implementation:** [dict.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-194)

Source: [dict.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-193) · [dict.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-119) · [LMX adapter: db.lm2:17936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17936) · [dict.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-193)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eab6179b517c14eb"></a>
## `dictExpand`

Expand or create the hashtable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `size` | `ulong` | Requested hash-table bucket capacity. † |

**LMX result type:** `int`.

```c
static int dictExpand ( dict * ht , unsigned long size )
```

**Native result:** `int`.

**Call shape [`dictExpand`](../db.lm2#L17992):**

```lm2
db\redis\hiredis\dictExpand(input_ht input_size)
```

**C implementation:** [dict.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-92)

Source: [dict.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-91) · [dict.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-116) · [LMX adapter: db.lm2:17984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17984) · [dict.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44143ce98ef4e967"></a>
## `dictFind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |
| `key` | `const: @` | Dictionary key to insert, locate, replace or remove. † |

**LMX result type:** `@dictEntry`.

```c
static dictEntry * dictFind ( dict * ht , const void * key )
```

**Native result:** `dictEntry *`.

**Call shape [`dictFind`](../db.lm2#L17955):**

```lm2
db\redis\hiredis\dictFind(input_ht input_key)
```

**C implementation:** [dict.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-255)

Source: [dict.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-121) · [LMX adapter: db.lm2:17948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17948)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_b61fc4bffd70b419"></a>
## `dictGenHashFunction`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @uchar` | Key bytes whose hash is computed. † |
| `len` | `int` | Number of key bytes included in the hash. † |

**LMX result type:** `uint`.

```c
static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )
```

**Native result:** `unsigned int`.

**Call shape [`dictGenHashFunction`](../db.lm2#L17635):**

```lm2
db\redis\hiredis\dictGenHashFunction(input_buf input_len)
```

<a id="worked-capi_b61fc4bffd70b419"></a>
**LMX example · `dictGenHashFunction`**

Compare the result of `dictGenHashFunction` with a reference value `expected` of the same type.

```lm2
uint: observed := db\redis\hiredis\dictGenHashFunction(buf len)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Generic hash function (a popular one from Bernstein).
I tested a few and this was the best.

</details>

**C implementation:** [dict.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-54)

Source: [dict.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-52) · [dict.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-113) · [LMX adapter: db.lm2:17627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17627) · [dict.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-114) · [LMX adapter: db.lm2:17627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17627) · [dict.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-52) · [dict.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-113) · [LMX adapter: db.lm2:17627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17627)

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

**Call shape [`dictInitIterator`](../db.lm2#L17917):**

```lm2
db\redis\hiredis\dictInitIterator(input_iter input_ht)
```

**C implementation:** [dict.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-270)

Source: [dict.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-122) · [LMX adapter: db.lm2:17911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17911)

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

**Call shape [`dictNext`](../db.lm2#L19741):**

```lm2
db\redis\hiredis\dictNext(input_iter)
```

**C implementation:** [dict.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-277)

Source: [dict.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-123) · [LMX adapter: db.lm2:19736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19736)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_eec8535436eb8863"></a>
## `dictRelease`

Clear & Release the hash table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@dict` | Hash dictionary containing its key/value entries and hash/equality/ownership callbacks. † |

```c
static void dictRelease ( dict * ht )
```

**Native result:** `void`.

**Call shape [`dictRelease`](../db.lm2#L19731):**

```lm2
db\redis\hiredis\dictRelease(input_ht)
```

**C implementation:** [dict.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-250)

Source: [dict.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-249) · [dict.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-120) · [LMX adapter: db.lm2:19726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19726) · [dict.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-249)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_e0afef6809a7fa0e"></a>
## `dictReplace`

Add an element, discarding the old if the key already exists. Return 1 if the key was added from scratch, 0 if there was already an element with such key and dictReplace() just performed a value update operation.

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

**Native result:** `int`.

**Call shape [`dictReplace`](../db.lm2#L17979):**

```lm2
db\redis\hiredis\dictReplace(input_ht input_key input_val)
```

**C implementation:** [dict.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-169)

Source: [dict.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-165) · [dict.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.h&lang=en#line-118) · [LMX adapter: db.lm2:17960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17960) · [dict.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fdict.c&lang=en#line-165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c20f64d947d812e6"></a>
## `ffc_from_chars_double`

When included from a FFC_IMPL translation unit, the critical-path API functions are declared always_inline so GCC inlines them at call sites in the same TU. In non-FFC_IMPL TUs the declarations are plain extern.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const: @char` | First character of the numeric text range to parse. † |
| `end` | `const: @char` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@double` | Receives the parsed numeric value in the requested destination representation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_double`](../db.lm2#L17429):**

```lm2
db\redis\hiredis\ffc_from_chars_double(input_start input_end input_out)
```

Source: [ffc.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-239) · [LMX adapter: db.lm2:17418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17418) · [ffc.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-254) · [LMX adapter: db.lm2:17418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17418) · [ffc.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-239) · [LMX adapter: db.lm2:17418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_9f6bb8556ee14c00"></a>
## `ffc_from_chars_double_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const: @char` | First character of the numeric text range to parse. † |
| `end` | `const: @char` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@double` | Receives the parsed numeric value in the requested destination representation. † |
| `options` | `ffc_parse_options` | Numeric parsing options selecting permitted formats and conversion behaviour. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_double_options`](../db.lm2#L17445):**

```lm2
db\redis\hiredis\ffc_from_chars_double_options(input_start input_end input_out input_options)
```

**Implementation in header:** [ffc.h:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3252) · [LMX adapter: db.lm2:17434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17434)

Source: [ffc.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-255) · [LMX adapter: db.lm2:17434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17434)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84adb41ef766db8e"></a>
## `ffc_from_chars_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const: @char` | First character of the numeric text range to parse. † |
| `end` | `const: @char` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@float` | Receives the parsed numeric value in the requested destination representation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_float`](../db.lm2#L17473):**

```lm2
db\redis\hiredis\ffc_from_chars_float(input_start input_end input_out)
```

<a id="worked-capi_84adb41ef766db8e"></a>
**LMX example · `ffc_from_chars_float`**

Collect the inputs of `ffc_from_chars_float` in one method description.

```lm2
ReadFfcFromCharsFloat:
    const: @char: start
    const: @char: end
    @float: givenOut
    return: db\redis\hiredis\ffc_result
    run:
        return: db\redis\hiredis\ffc_from_chars_float(start end givenOut)
```

Calling `run` yields a `ffc_result` value that another method of the same input type can receive.

Source: [ffc.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-263) · [LMX adapter: db.lm2:17464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17464)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_f85d584416170f96"></a>
## `ffc_from_chars_float_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const: @char` | First character of the numeric text range to parse. † |
| `end` | `const: @char` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@float` | Receives the parsed numeric value in the requested destination representation. † |
| `options` | `ffc_parse_options` | Numeric parsing options selecting permitted formats and conversion behaviour. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_from_chars_float_options`](../db.lm2#L17489):**

```lm2
db\redis\hiredis\ffc_from_chars_float_options(input_start input_end input_out input_options)
```

**Implementation in header:** [ffc.h:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3278) · [LMX adapter: db.lm2:17478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17478)

Source: [ffc.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-264) · [LMX adapter: db.lm2:17478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17478)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_40b401407505a808"></a>
## `ffc_parse_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `out` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_double ( size_t len , const char * input , double * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_double`](../db.lm2#L19040):**

```lm2
db\redis\hiredis\ffc_parse_double(input_len input_input input_out)
```

**Implementation in header:** [ffc.h:3265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3265) · [LMX adapter: db.lm2:19031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19031)

Source: [ffc.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-211) · [LMX adapter: db.lm2:19031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19031)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1d9bc786dd3ccf3f"></a>
## `ffc_parse_double_simple`

A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `double`.

```c
double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )
```

**Native result:** `double`.

**Call shape [`ffc_parse_double_simple`](../db.lm2#L19056):**

```lm2
db\redis\hiredis\ffc_parse_double_simple(input_len input_input input_outcome)
```

**Implementation in header:** [ffc.h:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3269) · [LMX adapter: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19045)

Source: [ffc.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-206) · [LMX adapter: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19045) · [ffc.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-210) · [LMX adapter: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19045) · [ffc.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-206) · [LMX adapter: db.lm2:19045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19045)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1f91e9b907ca0bc7"></a>
## `ffc_parse_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `s` | `const: @char` | Source numeric text to parse. † |
| `out` | `@float` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_float ( size_t len , const char * s , float * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_float`](../db.lm2#L19085):**

```lm2
db\redis\hiredis\ffc_parse_float(input_len input_s input_out)
```

**Implementation in header:** [ffc.h:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3288) · [LMX adapter: db.lm2:19076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19076)

Source: [ffc.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-262) · [LMX adapter: db.lm2:19076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19076)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_51d67e7a15bf968f"></a>
## `ffc_parse_float_simple`

A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `s` | `const: @char` | Source numeric text to parse. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `float`.

```c
float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )
```

**Native result:** `float`.

**Call shape [`ffc_parse_float_simple`](../db.lm2#L19071):**

```lm2
db\redis\hiredis\ffc_parse_float_simple(input_len input_s input_outcome)
```

**Implementation in header:** [ffc.h:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3292) · [LMX adapter: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19060)

Source: [ffc.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-257) · [LMX adapter: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19060) · [ffc.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-261) · [LMX adapter: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19060) · [ffc.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-257) · [LMX adapter: db.lm2:19060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19060)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c414a583cbf0fbd3"></a>
## `ffc_parse_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@int32_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_i32`](../db.lm2#L18978):**

```lm2
db\redis\hiredis\ffc_parse_i32(input_len input_input input_base input_out)
```

**Implementation in header:** [ffc.h:3315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3315) · [LMX adapter: db.lm2:18967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18967)

Source: [ffc.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-268) · [LMX adapter: db.lm2:18967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18967)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_486ca6eb613bbb8b"></a>
## `ffc_parse_i32_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `int32_t`.

```c
int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `int32_t`.

**Call shape [`ffc_parse_i32_simple`](../db.lm2#L18915):**

```lm2
db\redis\hiredis\ffc_parse_i32_simple(input_len input_input input_base input_outcome)
```

**Implementation in header:** [ffc.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3346) · [LMX adapter: db.lm2:18904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18904)

Source: [ffc.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-277) · [LMX adapter: db.lm2:18904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18904)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44a0be4da138442c"></a>
## `ffc_parse_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_i64`](../db.lm2#L18994):**

```lm2
db\redis\hiredis\ffc_parse_i64(input_len input_input input_base input_out)
```

**Implementation in header:** [ffc.h:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3301) · [LMX adapter: db.lm2:18983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18983)

Source: [ffc.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-266) · [LMX adapter: db.lm2:18983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18983)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_155d64650e0de4f0"></a>
## `ffc_parse_i64_simple`

A simplified API; the result will be 0 on error, not uninitialized. If outcome is null, it will not be written to

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `int64_t`.

```c
int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `int64_t`.

**Call shape [`ffc_parse_i64_simple`](../db.lm2#L18932):**

```lm2
db\redis\hiredis\ffc_parse_i64_simple(input_len input_input input_base input_outcome)
```

**Implementation in header:** [ffc.h:3330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3330) · [LMX adapter: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18919)

Source: [ffc.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-271) · [LMX adapter: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18919) · [ffc.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-275) · [LMX adapter: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18919) · [ffc.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-271) · [LMX adapter: db.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_2ad69eaf16e0f6e6"></a>
## `ffc_parse_json_number`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `const: @char` | First character of the numeric text range to parse. † |
| `end` | `const: @char` | One-past-end boundary of the numeric text range to parse. † |
| `out` | `@ffc_json_number` | Receives the parsed numeric value in the requested destination representation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_json_number`](../db.lm2#L17459):**

```lm2
db\redis\hiredis\ffc_parse_json_number(input_start input_end input_out)
```

<a id="worked-capi_2ad69eaf16e0f6e6"></a>
**LMX example · `ffc_parse_json_number`**

Collect the inputs of `ffc_parse_json_number` in one method description.

```lm2
ReadFfcParseJsonNumber:
    const: @char: start
    const: @char: end
    @db\redis\hiredis\ffc_json_number: givenOut
    return: db\redis\hiredis\ffc_result
    run:
        return: db\redis\hiredis\ffc_parse_json_number(start end givenOut)
```

Calling `run` yields a `ffc_result` value that another method of the same input type can receive.

**Implementation in header:** [ffc.h:3363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3363) · [LMX adapter: db.lm2:17450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17450)

Source: [ffc.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-304) · [LMX adapter: db.lm2:17450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17450)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_47c6178c8c2bca40"></a>
## `ffc_parse_options_default`

section: parse

### Arguments

No arguments.

**LMX result type:** `ffc_parse_options`.

```c
ffc_parse_options ffc_parse_options_default ( void )
```

**Native result:** `ffc_parse_options`.

**Call shape [`ffc_parse_options_default`](../db.lm2#L19113):**

```lm2
db\redis\hiredis\ffc_parse_options_default()
```

**Implementation in header:** [ffc.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-1226) · [LMX adapter: db.lm2:19107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19107)

Source: [ffc.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-1224) · [LMX adapter: db.lm2:19107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19107) · [ffc.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-185) · [LMX adapter: db.lm2:19107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19107)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_d416b928c9cdea1d"></a>
## `ffc_parse_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@uint32_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_u32`](../db.lm2#L19010):**

```lm2
db\redis\hiredis\ffc_parse_u32(input_len input_input input_base input_out)
```

**Implementation in header:** [ffc.h:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3322) · [LMX adapter: db.lm2:18999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18999)

Source: [ffc.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-269) · [LMX adapter: db.lm2:18999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18999)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_184dd47bcb413711"></a>
## `ffc_parse_u32_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `uint32_t`.

```c
uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint32_t`.

**Call shape [`ffc_parse_u32_simple`](../db.lm2#L18947):**

```lm2
db\redis\hiredis\ffc_parse_u32_simple(input_len input_input input_base input_outcome)
```

**Implementation in header:** [ffc.h:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3354) · [LMX adapter: db.lm2:18936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18936)

Source: [ffc.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-278) · [LMX adapter: db.lm2:18936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_014edf9043f2ce65"></a>
## `ffc_parse_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `out` | `@uint64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `ffc_result`.

```c
ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )
```

**Native result:** `ffc_result`.

**Call shape [`ffc_parse_u64`](../db.lm2#L19026):**

```lm2
db\redis\hiredis\ffc_parse_u64(input_len input_input input_base input_out)
```

**Implementation in header:** [ffc.h:3308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3308) · [LMX adapter: db.lm2:19015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19015)

Source: [ffc.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-267) · [LMX adapter: db.lm2:19015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19015)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_88b5858c0731f8fc"></a>
## `ffc_parse_u64_simple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | Length of the source numeric text in bytes. † |
| `input` | `const: @char` | Input data consumed by the operation. † |
| `base` | `int` | Radix used for integer conversion. † |
| `outcome` | `@ffc_outcome` | Receives conversion status bits: success, invalid input or numeric out-of-range. † |

**LMX result type:** `uint64_t`.

```c
uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint64_t`.

**Call shape [`ffc_parse_u64_simple`](../db.lm2#L18962):**

```lm2
db\redis\hiredis\ffc_parse_u64_simple(input_len input_input input_base input_outcome)
```

**Implementation in header:** [ffc.h:3338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-3338) · [LMX adapter: db.lm2:18951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18951)

Source: [ffc.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fffc.h&lang=en#line-276) · [LMX adapter: db.lm2:18951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18951)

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

**Call shape [`freeRedisRunLoop`](../db.lm2#L19690):**

```lm2
db\redis\hiredis\freeRedisRunLoop(input_redisRunLoop)
```

**Implementation in header:** [macosx.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-48) · [LMX adapter: db.lm2:19685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19685)

Source: [macosx.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-48) · [LMX adapter: db.lm2:19685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19685)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_622ed1acc07f52ac"></a>
## `freeReplyObject`

Function to free the reply objects hiredis returns by default.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reply` | `@` | Redis RESP reply tree, including nested arrays and string values, to release. † |

```c
void freeReplyObject ( void * reply )
```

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

Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

**Call shape [`freeReplyObject`](../db.lm2#L19621):**

```lm2
db\redis\hiredis\freeReplyObject(input_reply)
```

<details>
<summary>Details from the library documentation</summary>

Free a reply object

</details>

**C implementation:** [hiredis.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-91)

Source: [hiredis.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-90) · [hiredis.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-136) · [LMX adapter: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19616) · [hiredis.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-137) · [LMX adapter: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19616) · [example.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-47) · [hiredis.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-90) · [hiredis.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-136) · [LMX adapter: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19616)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:137 (hiredis: freeReplyObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-137) · [LMX adapter: db.lm2:19616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19616)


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

**Call shape [`hi_calloc`](../db.lm2#L20100):**

```lm2
db\redis\hiredis\hi_calloc(input_nmemb input_size)
```

**C implementation:** [alloc.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-70)

**Implementation in header:** [alloc.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-62) · [LMX adapter: db.lm2:20093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20093)

Source: [alloc.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-85) · [LMX adapter: db.lm2:20093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20093)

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

**Call shape [`hi_free`](../db.lm2#L19607):**

```lm2
db\redis\hiredis\hi_free(input_ptr)
```

**C implementation:** [alloc.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-86)

**Implementation in header:** [alloc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-78) · [LMX adapter: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19603)

Source: [alloc.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-88) · [LMX adapter: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19603)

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

**Call shape [`hi_malloc`](../db.lm2#L20109):**

```lm2
db\redis\hiredis\hi_malloc(input_size)
```

**C implementation:** [alloc.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-66)

**Implementation in header:** [alloc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-58) · [LMX adapter: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20104)

Source: [alloc.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-84) · [LMX adapter: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20104)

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

**Call shape [`hi_realloc`](../db.lm2#L17787):**

```lm2
db\redis\hiredis\hi_realloc(input_ptr input_size)
```

**C implementation:** [alloc.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-78)

**Implementation in header:** [alloc.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-70) · [LMX adapter: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17780)

Source: [alloc.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-86) · [LMX adapter: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17780)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_561f2934b320712c"></a>
## `hi_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * hi_strdup ( const char * str )
```

**Native result:** `char *`.

**Call shape [`hi_strdup`](../db.lm2#L16959):**

```lm2
db\redis\hiredis\hi_strdup(input_str)
```

**C implementation:** [alloc.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-82)

**Implementation in header:** [alloc.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-74) · [LMX adapter: db.lm2:16954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16954)

Source: [alloc.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-87) · [LMX adapter: db.lm2:16954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16954)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5f2e7f93f9abcdca"></a>
## `hiredisResetAllocators`

Reset allocators to use libc defaults

### Arguments

No arguments.

```c
void hiredisResetAllocators ( void )
```

**Native result:** `void`.

**Call shape [`hiredisResetAllocators`](../db.lm2#L19153):**

```lm2
db\redis\hiredis\hiredisResetAllocators()
```

**C implementation:** [alloc.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-54)

Source: [alloc.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-53) · [alloc.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-51) · [LMX adapter: db.lm2:19148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_1deb0c51eaec7ca4"></a>
## `hiredisSetAllocators`

Override hiredis' allocators with ones supplied by the user

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ha` | `@hiredisAllocFuncs` | Allocation function table used for hiredis memory management. † |

**LMX result type:** `hiredisAllocFuncs`.

```c
hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )
```

**Native result:** `hiredisAllocFuncs`.

**Call shape [`hiredisSetAllocators`](../db.lm2#L19761):**

```lm2
db\redis\hiredis\hiredisSetAllocators(input_ha)
```

<a id="worked-capi_1deb0c51eaec7ca4"></a>
**LMX example · `hiredisSetAllocators`**

Collect the inputs of `hiredisSetAllocators` in one method description.

```lm2
ReadHiredisSetAllocators:
    @db\redis\hiredis\hiredisAllocFuncs: ha
    return: db\redis\hiredis\hiredisAllocFuncs
    run:
        return: db\redis\hiredis\hiredisSetAllocators(ha)
```

Calling `run` yields a `hiredisAllocFuncs` value that another method of the same input type can receive.

**C implementation:** [alloc.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-45)

Source: [alloc.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-44) · [alloc.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.h&lang=en#line-50) · [LMX adapter: db.lm2:19755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19755) · [alloc.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Falloc.c&lang=en#line-44)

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

**Call shape [`on_handle_close`](../db.lm2#L19985):**

```lm2
db\redis\hiredis\on_handle_close(input_handle)
```

**Implementation in header:** [libuv.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-91) · [LMX adapter: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19981)

Source: [libuv.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-91) · [LMX adapter: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19981)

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

**Call shape [`on_timer_close`](../db.lm2#L19990):**

```lm2
db\redis\hiredis\on_timer_close(input_handle)
```

**Implementation in header:** [libuv.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-81) · [LMX adapter: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19981)

Source: [libuv.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-81) · [LMX adapter: db.lm2:19981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19981)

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

**Call shape [`redisAeAddRead`](../db.lm2#L19394):**

```lm2
db\redis\hiredis\redisAeAddRead(input_privdata)
```

**Implementation in header:** [ae.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-59) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ae.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-59) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisAeAddWrite`](../db.lm2#L19399):**

```lm2
db\redis\hiredis\redisAeAddWrite(input_privdata)
```

**Implementation in header:** [ae.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-77) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ae.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-77) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisAeAttach`](../db.lm2#L17890):**

```lm2
db\redis\hiredis\redisAeAttach(input_loop input_ac)
```

**Implementation in header:** [ae.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-102) · [LMX adapter: db.lm2:17883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17883)

Source: [ae.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-102) · [LMX adapter: db.lm2:17883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17883)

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

**Call shape [`redisAeCleanup`](../db.lm2#L19404):**

```lm2
db\redis\hiredis\redisAeCleanup(input_privdata)
```

**Implementation in header:** [ae.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-95) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ae.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-95) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisAeDelRead`](../db.lm2#L19409):**

```lm2
db\redis\hiredis\redisAeDelRead(input_privdata)
```

**Implementation in header:** [ae.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-68) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ae.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-68) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisAeDelWrite`](../db.lm2#L19414):**

```lm2
db\redis\hiredis\redisAeDelWrite(input_privdata)
```

**Implementation in header:** [ae.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-86) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ae.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-86) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisAeReadEvent`](../db.lm2#L17870):**

```lm2
db\redis\hiredis\redisAeReadEvent(input_el input_fd input_privdata input_mask)
```

**Implementation in header:** [ae.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-45) · [LMX adapter: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17860)

Source: [ae.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-45) · [LMX adapter: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17860)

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

**Call shape [`redisAeWriteEvent`](../db.lm2#L17878):**

```lm2
db\redis\hiredis\redisAeWriteEvent(input_el input_fd input_privdata input_mask)
```

**Implementation in header:** [ae.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-52) · [LMX adapter: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17860)

Source: [ae.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fae.h&lang=en#line-52) · [LMX adapter: db.lm2:17860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17860)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_17e4234e0279bd7a"></a>
## `redisAppendCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int redisAppendCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `int`.

**Call form `redisAppendCommand`:** variadic arguments require a finite typed specialization

**C implementation:** [hiredis.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1160)

Source: [hiredis.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-347) · [LMX description: databases_hiredis.lmx:314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:347 (hiredis: redisAppendCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-347) · [LMX description: databases_hiredis.lmx:314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-314)


<a id="method-capi_61a4b4b1d14d8b7a"></a>
## `redisAppendCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const: @@char` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const: @size_t` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `int`.

```c
int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Call shape [`redisAppendCommandArgv`](../db.lm2#L18349):**

```lm2
db\redis\hiredis\redisAppendCommandArgv(input_c input_argc input_argv input_argvlen)
```

**C implementation:** [hiredis.c:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1170)

Source: [hiredis.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-348) · [LMX adapter: db.lm2:18338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18338)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:348 (hiredis: redisAppendCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-348) · [LMX adapter: db.lm2:18338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18338)


<a id="method-capi_22ad5640fbe781bb"></a>
## `redisAppendFormattedCommand`

Write a formatted command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `cmd` | `const: @char` | Already RESP-formatted command bytes to queue or send. † |
| `len` | `size_t` | Length of the RESP-formatted command in bytes. † |

**LMX result type:** `int`.

```c
int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )
```

**Native result:** `int`.

**Call shape [`redisAppendFormattedCommand`](../db.lm2#L18262):**

```lm2
db\redis\hiredis\redisAppendFormattedCommand(input_c input_cmd input_len)
```

**C implementation:** [hiredis.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1129)

Source: [hiredis.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-340) · [LMX adapter: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18251) · [hiredis.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-342) · [LMX adapter: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18251) · [hiredis.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-340) · [LMX adapter: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18251)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:342 (hiredis: redisAppendFormattedCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-342) · [LMX adapter: db.lm2:18251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18251)


<a id="method-capi_0b1ee0ce1c286c18"></a>
## `redisAsyncCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**C implementation:** [async.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-985)

Source: [async.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-144) · [LMX description: databases_hiredis.lmx:317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-317) · [example-poll.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:144 (hiredis: redisAsyncCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-144) · [LMX description: databases_hiredis.lmx:317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-317)


<a id="method-capi_a431c12dac94a1fb"></a>
## `redisAsyncCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const: @@char` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const: @size_t` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `int`.

```c
int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Call shape [`redisAsyncCommandArgv`](../db.lm2#L18113):**

```lm2
db\redis\hiredis\redisAsyncCommandArgv(input_ac input_fn input_privdata input_argc input_argv input_argvlen)
```

**C implementation:** [async.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-994)

Source: [async.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-145) · [LMX adapter: db.lm2:18098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18098)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:145 (hiredis: redisAsyncCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-145) · [LMX adapter: db.lm2:18098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18098)


<a id="method-capi_0c4e7861afb94ae4"></a>
## `redisAsyncConnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**Call shape [`redisAsyncConnect`](../db.lm2#L17514):**

```lm2
db\redis\hiredis\redisAsyncConnect(input_ip input_port)
```

**C implementation:** [async.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-201)

Source: [async.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-120) · [LMX adapter: db.lm2:17507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17507) · [example-poll.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:120 (hiredis: redisAsyncConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-120) · [LMX adapter: db.lm2:17507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17507)


<a id="method-capi_83edad76e9bec3a1"></a>
## `redisAsyncConnectBind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const: @char` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectBind`](../db.lm2#L17547):**

```lm2
db\redis\hiredis\redisAsyncConnectBind(input_ip input_port input_source_addr)
```

**C implementation:** [async.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-207)

Source: [async.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-121) · [LMX adapter: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:121 (hiredis: redisAsyncConnectBind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-121) · [LMX adapter: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17538)


<a id="method-capi_09de4a221fa36d19"></a>
## `redisAsyncConnectBindWithReuse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const: @char` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectBindWithReuse`](../db.lm2#L17554):**

```lm2
db\redis\hiredis\redisAsyncConnectBindWithReuse(input_ip input_port input_source_addr)
```

**C implementation:** [async.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-215)

Source: [async.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-122) · [LMX adapter: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:122 (hiredis: redisAsyncConnectBindWithReuse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-122) · [LMX adapter: db.lm2:17538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17538)


<a id="method-capi_1ecfffa584a16868"></a>
## `redisAsyncConnectUnix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectUnix ( const char * path )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectUnix`](../db.lm2#L16936):**

```lm2
db\redis\hiredis\redisAsyncConnectUnix(input_path)
```

**C implementation:** [async.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-224)

Source: [async.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-124) · [LMX adapter: db.lm2:16931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16931)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:124 (hiredis: redisAsyncConnectUnix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-124) · [LMX adapter: db.lm2:16931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16931)


<a id="method-capi_6ec48896532c5ceb"></a>
## `redisAsyncConnectWithOptions`

Functions that proxy to hiredis

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @redisOptions` | Redis connection options: endpoint, connection flags, timeout and callback-related settings. † |

**LMX result type:** `@redisAsyncContext`.

```c
redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )
```

**Native result:** `redisAsyncContext *`.

**Call shape [`redisAsyncConnectWithOptions`](../db.lm2#L19711):**

```lm2
db\redis\hiredis\redisAsyncConnectWithOptions(input_options)
```

<a id="worked-capi_6ec48896532c5ceb"></a>
**LMX example · `redisAsyncConnectWithOptions`**

Save the address returned by `redisAsyncConnectWithOptions` and check it before accessing the data.

```lm2
@db\redis\hiredis\redisAsyncContext: address := db\redis\hiredis\redisAsyncConnectWithOptions(options)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [async.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-172)

Source: [async.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-118) · [LMX adapter: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19704) · [async.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-119) · [LMX adapter: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19704) · [async.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-118) · [LMX adapter: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19704)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:119 (hiredis: redisAsyncConnectWithOptions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-119) · [LMX adapter: db.lm2:19704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19704)


<a id="method-capi_58e2fd3c29629174"></a>
## `redisAsyncDisconnect`

Tries to do a clean disconnect from Redis, meaning it stops new commands from being issued, but tries to flush the output buffer and execute callbacks for all remaining replies. When this function is called from a callback, there might be more replies and we can safely defer disconnecting to redisProcessCallbacks(). Otherwise, we can only disconnect immediately when there are no pending callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncDisconnect ( redisAsyncContext * ac )
```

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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**Call shape [`redisAsyncDisconnect`](../db.lm2#L19806):**

```lm2
db\redis\hiredis\redisAsyncDisconnect(input_ac)
```

**C implementation:** [async.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-460)

Source: [async.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-454) · [async.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-131) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798) · [example-poll.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-19)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:131 (hiredis: redisAsyncDisconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-131) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


<a id="method-capi_ebf5fb4dd47db3ec"></a>
## `redisAsyncFormattedCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `cmd` | `const: @char` | Already RESP-formatted command bytes to queue or send. † |
| `len` | `size_t` | Length of the RESP-formatted command in bytes. † |

**LMX result type:** `int`.

```c
int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )
```

**Native result:** `int`.

**Call shape [`redisAsyncFormattedCommand`](../db.lm2#L18073):**

```lm2
db\redis\hiredis\redisAsyncFormattedCommand(input_ac input_fn input_privdata input_cmd input_len)
```

**C implementation:** [async.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1006)

Source: [async.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-146) · [LMX adapter: db.lm2:18060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18060)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:146 (hiredis: redisAsyncFormattedCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-146) · [LMX adapter: db.lm2:18060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18060)


<a id="method-capi_90ab66d82a8938c0"></a>
## `redisAsyncFree`

Free the async context. When this function is called from a callback, control needs to be returned to redisProcessCallbacks() before actual free'ing. To do so, a flag is set on the context which is picked up by redisProcessCallbacks(). Otherwise, the context is immediately free'd.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncFree ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape [`redisAsyncFree`](../db.lm2#L19814):**

```lm2
db\redis\hiredis\redisAsyncFree(input_ac)
```

**C implementation:** [async.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-415)

Source: [async.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-411) · [async.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-132) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:132 (hiredis: redisAsyncFree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-132) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


<a id="method-capi_3ec6cf1138b5bda5"></a>
## `redisAsyncHandleRead`

Handle read/write events

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |

```c
void redisAsyncHandleRead ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape [`redisAsyncHandleRead`](../db.lm2#L19820):**

```lm2
db\redis\hiredis\redisAsyncHandleRead(input_ac)
```

<details>
<summary>Details from the library documentation</summary>

This function should be called when the socket is readable.
It processes all replies that can be read and executes their callbacks.

</details>

**C implementation:** [async.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-724)

Source: [async.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-721) · [async.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-134) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798) · [async.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-135) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:135 (hiredis: redisAsyncHandleRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-135) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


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

**Call shape [`redisAsyncHandleTimeout`](../db.lm2#L19825):**

```lm2
db\redis\hiredis\redisAsyncHandleTimeout(input_ac)
```

**C implementation:** [async.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-776)

Source: [async.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-137) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:137 (hiredis: redisAsyncHandleTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-137) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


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

**Call shape [`redisAsyncHandleWrite`](../db.lm2#L19830):**

```lm2
db\redis\hiredis\redisAsyncHandleWrite(input_ac)
```

**C implementation:** [async.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-759)

Source: [async.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-136) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:136 (hiredis: redisAsyncHandleWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-136) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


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

**Call shape [`redisAsyncRead`](../db.lm2#L19835):**

```lm2
db\redis\hiredis\redisAsyncRead(input_ac)
```

**C implementation:** [async.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-709)

Source: [async.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-138) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:138 (hiredis: redisAsyncRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-138) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**Call shape [`redisAsyncSetConnectCallback`](../db.lm2#L18125):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallback(input_ac input_fn)
```

**C implementation:** [async.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-252)

Source: [async.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-125) · [LMX adapter: db.lm2:18118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18118) · [example-poll.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:125 (hiredis: redisAsyncSetConnectCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-125) · [LMX adapter: db.lm2:18118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18118)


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

**Call shape [`redisAsyncSetConnectCallbackNC`](../db.lm2#L18137):**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallbackNC(input_ac input_fn)
```

**C implementation:** [async.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-256)

Source: [async.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-126) · [LMX adapter: db.lm2:18130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:126 (hiredis: redisAsyncSetConnectCallbackNC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-126) · [LMX adapter: db.lm2:18130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18130)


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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**Call shape [`redisAsyncSetDisconnectCallback`](../db.lm2#L18149):**

```lm2
db\redis\hiredis\redisAsyncSetDisconnectCallback(input_ac input_fn)
```

**C implementation:** [async.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-260)

Source: [async.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-127) · [LMX adapter: db.lm2:18142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18142) · [example-poll.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-54)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:127 (hiredis: redisAsyncSetDisconnectCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-127) · [LMX adapter: db.lm2:18142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18142)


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

**Call shape [`redisAsyncSetPushCallback`](../db.lm2#L18055):**

```lm2
db\redis\hiredis\redisAsyncSetPushCallback(input_ac input_fn)
```

**C implementation:** [async.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1011)

Source: [async.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-129) · [LMX adapter: db.lm2:18048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18048)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:129 (hiredis: redisAsyncSetPushCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-129) · [LMX adapter: db.lm2:18048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18048)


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

**Call shape [`redisAsyncSetTimeout`](../db.lm2#L18198):**

```lm2
db\redis\hiredis\redisAsyncSetTimeout(input_ac input_tv)
```

**C implementation:** [async.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-1017)

Source: [async.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-130) · [LMX adapter: db.lm2:18190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:130 (hiredis: redisAsyncSetTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-130) · [LMX adapter: db.lm2:18190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18190)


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

**Call shape [`redisAsyncWrite`](../db.lm2#L19840):**

```lm2
db\redis\hiredis\redisAsyncWrite(input_ac)
```

**C implementation:** [async.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-741)

Source: [async.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-139) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Asynchronous I/O](https://en.wikipedia.org/wiki/Asynchronous_I/O) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:139 (hiredis: redisAsyncWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-139) · [LMX adapter: db.lm2:19798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19798)


<a id="method-capi_0105c75108213bcd"></a>
## `redisBufferRead`

Use this function to handle a read event on the descriptor. It will try and read some bytes from the socket and feed them to the reply parser.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisBufferRead ( redisContext * c )
```

**Native result:** `int`.

**Call shape [`redisBufferRead`](../db.lm2#L19852):**

```lm2
db\redis\hiredis\redisBufferRead(input_c)
```

<a id="worked-capi_0105c75108213bcd"></a>
**LMX example · `redisBufferRead`**

Compare the result of `redisBufferRead` with a reference value `expected` of the same type.

```lm2
int: observed := db\redis\hiredis\redisBufferRead(c)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

After this function is called, you may use redisGetReplyFromReader to
see if there is a reply available.

</details>

**C implementation:** [hiredis.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-983)

Source: [hiredis.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-978) · [hiredis.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-330) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:330 (hiredis: redisBufferRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-330) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)


<a id="method-capi_a52bcefafbc2c14e"></a>
## `redisBufferWrite`

Write the output buffer to the socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `done` | `@int` | Receives whether all pending Redis output has been written. † |

**LMX result type:** `int`.

```c
int redisBufferWrite ( redisContext * c , int * done )
```

**Native result:** `int`.

**Call shape [`redisBufferWrite`](../db.lm2#L18402):**

```lm2
db\redis\hiredis\redisBufferWrite(input_c input_done)
```

<a id="worked-capi_a52bcefafbc2c14e"></a>
**LMX example · `redisBufferWrite`**

Compare the result of `redisBufferWrite` with a reference value `expected` of the same type.

```lm2
int: observed := db\redis\hiredis\redisBufferWrite(c done)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Returns REDIS_OK when the buffer is empty, or (a part of) the buffer was
successfully written to the socket. When the buffer is empty after the
write operation, "done" is set to 1 (if given).

Returns REDIS_ERR if an unrecoverable error occurred in the underlying
c->funcs->write function.

</details>

**C implementation:** [hiredis.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1011)

Source: [hiredis.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1002) · [hiredis.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-331) · [LMX adapter: db.lm2:18394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18394) · [hiredis.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1002)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:331 (hiredis: redisBufferWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-331) · [LMX adapter: db.lm2:18394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18394)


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

**Call shape [`redisCheckConnectDone`](../db.lm2#L18390):**

```lm2
db\redis\hiredis\redisCheckConnectDone(input_c input_completed)
```

**C implementation:** [net.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-375)

Source: [net.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-52) · [LMX adapter: db.lm2:18383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18383)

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

**Call shape [`redisCheckSocketError`](../db.lm2#L19857):**

```lm2
db\redis\hiredis\redisCheckSocketError(input_c)
```

**C implementation:** [net.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-433)

Source: [net.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-44) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_180454d543fad9c2"></a>
## `redisCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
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

Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

**C implementation:** [hiredis.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1217)

Source: [hiredis.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-356) · [LMX description: databases_hiredis.lmx:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-343) · [example.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:356 (hiredis: redisCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-356) · [LMX description: databases_hiredis.lmx:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-343)


<a id="method-capi_b917bba49abc7171"></a>
## `redisCommandArgv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const: @@char` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const: @size_t` | Length or extent of the data referenced by `argv`. † |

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

Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

**Call shape [`redisCommandArgv`](../db.lm2#L18364):**

```lm2
db\redis\hiredis\redisCommandArgv(input_c input_argc input_argv input_argvlen)
```

**C implementation:** [hiredis.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1225)

Source: [hiredis.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-357) · [LMX adapter: db.lm2:18353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18353) · [example.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-36)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:357 (hiredis: redisCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-357) · [LMX adapter: db.lm2:18353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18353)


<a id="method-capi_0f369f836396b201"></a>
## `redisConnect`

Connect to a Redis instance. On error the field error in the returned context will be set to the return value of the error function. When no set of reply functions is given, the default set will be used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnect ( const char * ip , int port )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnect`](../db.lm2#L17527):**

```lm2
db\redis\hiredis\redisConnect(input_ip input_port)
```

**C implementation:** [hiredis.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-885)

Source: [hiredis.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-882) · [hiredis.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-300) · [LMX adapter: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:300 (hiredis: redisConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-300) · [LMX adapter: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17518)


<a id="method-capi_8056b9b91dddc767"></a>
## `redisConnectBindNonBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const: @char` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectBindNonBlock`](../db.lm2#L17567):**

```lm2
db\redis\hiredis\redisConnectBindNonBlock(input_ip input_port input_source_addr)
```

**C implementation:** [hiredis.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-905)

Source: [hiredis.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-303) · [LMX adapter: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17558)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:303 (hiredis: redisConnectBindNonBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-303) · [LMX adapter: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17558)


<a id="method-capi_99d77ffa2485b14b"></a>
## `redisConnectBindNonBlockWithReuse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `source_addr` | `const: @char` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectBindNonBlockWithReuse`](../db.lm2#L17574):**

```lm2
db\redis\hiredis\redisConnectBindNonBlockWithReuse(input_ip input_port input_source_addr)
```

**C implementation:** [hiredis.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-914)

Source: [hiredis.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-305) · [LMX adapter: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17558)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:305 (hiredis: redisConnectBindNonBlockWithReuse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-305) · [LMX adapter: db.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17558)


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

**Call shape [`redisConnectFd`](../db.lm2#L19243):**

```lm2
db\redis\hiredis\redisConnectFd(input_fd)
```

**C implementation:** [hiredis.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-943)

Source: [hiredis.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-310) · [LMX adapter: db.lm2:19238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19238)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:310 (hiredis: redisConnectFd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-310) · [LMX adapter: db.lm2:19238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19238)


<a id="method-capi_2df90ea392573b13"></a>
## `redisConnectNonBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectNonBlock ( const char * ip , int port )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectNonBlock`](../db.lm2#L17533):**

```lm2
db\redis\hiredis\redisConnectNonBlock(input_ip input_port)
```

**C implementation:** [hiredis.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-898)

Source: [hiredis.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-302) · [LMX adapter: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:302 (hiredis: redisConnectNonBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-302) · [LMX adapter: db.lm2:17518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17518)


<a id="method-capi_7eb0d7c9a7b51076"></a>
## `redisConnectUnix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectUnix ( const char * path )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectUnix`](../db.lm2#L16945):**

```lm2
db\redis\hiredis\redisConnectUnix(input_path)
```

**C implementation:** [hiredis.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-923)

Source: [hiredis.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-307) · [LMX adapter: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16940)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:307 (hiredis: redisConnectUnix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-307) · [LMX adapter: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16940)


<a id="method-capi_9e08f133778f5b47"></a>
## `redisConnectUnixNonBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@redisContext`.

```c
redisContext * redisConnectUnixNonBlock ( const char * path )
```

**Native result:** `redisContext *`.

**Call shape [`redisConnectUnixNonBlock`](../db.lm2#L16950):**

```lm2
db\redis\hiredis\redisConnectUnixNonBlock(input_path)
```

**C implementation:** [hiredis.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-936)

Source: [hiredis.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-309) · [LMX adapter: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16940)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:309 (hiredis: redisConnectUnixNonBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-309) · [LMX adapter: db.lm2:16940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16940)


<a id="method-capi_3b8a2746a2ea4b2f"></a>
## `redisConnectUnixWithTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `tv` | `const: struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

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

Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

**Call shape [`redisConnectUnixWithTimeout`](../db.lm2#L17502):**

```lm2
db\redis\hiredis\redisConnectUnixWithTimeout(input_path input_tv)
```

**C implementation:** [hiredis.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-929)

Source: [hiredis.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-308) · [LMX adapter: db.lm2:17494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17494) · [example.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:308 (hiredis: redisConnectUnixWithTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-308) · [LMX adapter: db.lm2:17494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17494)


<a id="method-capi_56cc03626d7bd5c0"></a>
## `redisConnectWithOptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `const: @redisOptions` | Redis connection options: endpoint, connection flags, timeout and callback-related settings. † |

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

Use an isolated Redis 6 or later instance with RESP3 and no required TLS or authentication. This example changes `key:*` entries. Example license — BSD-3-Clause.

**Call shape [`redisConnectWithOptions`](../db.lm2#L19721):**

```lm2
db\redis\hiredis\redisConnectWithOptions(input_options)
```

**C implementation:** [hiredis.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-815)

Source: [hiredis.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-299) · [LMX adapter: db.lm2:19715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19715) · [example-push.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-push.c&lang=en#line-130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:299 (hiredis: redisConnectWithOptions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-299) · [LMX adapter: db.lm2:19715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19715)


<a id="method-capi_13bae3d6d987b06a"></a>
## `redisConnectWithTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `tv` | `const: struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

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

Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

**Call shape [`redisConnectWithTimeout`](../db.lm2#L17609):**

```lm2
db\redis\hiredis\redisConnectWithTimeout(input_ip input_port input_tv)
```

**C implementation:** [hiredis.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-891)

Source: [hiredis.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-301) · [LMX adapter: db.lm2:17599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17599) · [example.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:301 (hiredis: redisConnectWithTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-301) · [LMX adapter: db.lm2:17599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17599)


<a id="method-capi_2d3ce92b3f6ff183"></a>
## `redisContextConnectBindTcp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `addr` | `const: @char` | Redis server host/address to connect to. † |
| `port` | `int` | Network port number for the endpoint. † |
| `timeout` | `const: @struct_timeval` | Maximum connection-establishment wait as a timeval interval. † |
| `source_addr` | `const: @char` | Local source address to bind before connecting to Redis. † |

**LMX result type:** `int`.

```c
int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )
```

**Native result:** `int`.

**Call shape [`redisContextConnectBindTcp`](../db.lm2#L18232):**

```lm2
db\redis\hiredis\redisContextConnectBindTcp(input_c input_addr input_port input_timeout input_source_addr)
```

**C implementation:** [net.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-701)

Source: [net.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-47) · [LMX adapter: db.lm2:18219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18219)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_755dc136337c847d"></a>
## `redisContextConnectTcp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `addr` | `const: @char` | Redis server host/address to connect to. † |
| `port` | `int` | Network port number for the endpoint. † |
| `timeout` | `const: @struct_timeval` | Maximum connection-establishment wait as a timeval interval. † |

**LMX result type:** `int`.

```c
int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )
```

**Native result:** `int`.

**Call shape [`redisContextConnectTcp`](../db.lm2#L18214):**

```lm2
db\redis\hiredis\redisContextConnectTcp(input_c input_addr input_port input_timeout)
```

**C implementation:** [net.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-696)

Source: [net.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-46) · [LMX adapter: db.lm2:18203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18203)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c80eaa03ef3b2bda"></a>
## `redisContextConnectUnix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `timeout` | `const: @struct_timeval` | Maximum connection-establishment wait as a timeval interval. † |

**LMX result type:** `int`.

```c
int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )
```

**Native result:** `int`.

**Call shape [`redisContextConnectUnix`](../db.lm2#L18246):**

```lm2
db\redis\hiredis\redisContextConnectUnix(input_c input_path input_timeout)
```

**C implementation:** [net.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-707)

Source: [net.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-50) · [LMX adapter: db.lm2:18237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18237)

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

**Call shape [`redisContextSetTcpUserTimeout`](../db.lm2#L18476):**

```lm2
db\redis\hiredis\redisContextSetTcpUserTimeout(input_c input_timeout)
```

**C implementation:** [net.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-265)

Source: [net.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-55) · [LMX adapter: db.lm2:18469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18469)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_08d3713f7c867bd6"></a>
## `redisContextSetTimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `tv` | `const: struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `int`.

```c
int redisContextSetTimeout ( redisContext * c , const struct timeval tv )
```

**Native result:** `int`.

**Call shape [`redisContextSetTimeout`](../db.lm2#L18307):**

```lm2
db\redis\hiredis\redisContextSetTimeout(input_c input_tv)
```

**C implementation:** [net.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-455)

Source: [net.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-45) · [LMX adapter: db.lm2:18299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18299)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_128bca8e69906960"></a>
## `redisCreateSSLContext`

Helper function to initialize an OpenSSL context that can be used to initiate SSL connections.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cacert_filename` | `const: @char` | Certificate-authority certificate file used to verify the Redis TLS peer. † |
| `capath` | `const: @char` | Directory containing trusted certificate-authority certificates. † |
| `cert_filename` | `const: @char` | Client certificate file used for Redis TLS authentication. † |
| `private_key_filename` | `const: @char` | Private-key file corresponding to the client TLS certificate. † |
| `server_name` | `const: @char` | TLS server name used for certificate validation and server-name indication. † |
| `error` | `@redisSSLContextError` | Receives the reason TLS-context creation failed. † |

**LMX result type:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContext ( const char * cacert_filename , const char * capath , const char * cert_filename , const char * private_key_filename , const char * server_name , redisSSLContextError * error )
```

**Native result:** `redisSSLContext *`.

**Call shape [`redisCreateSSLContext`](../db.lm2#L17395):**

```lm2
db\redis\hiredis\redisCreateSSLContext(input_cacert_filename input_capath input_cert_filename input_private_key_filename input_server_name input_error)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [ssl.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-251)

Source: [ssl.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-247) · [hiredis_ssl.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-117) · [LMX adapter: db.lm2:17379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17379) · [hiredis_ssl.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-140) · [LMX adapter: db.lm2:17379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17379) · [ssl.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-247) · [hiredis_ssl.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-117) · [LMX adapter: db.lm2:17379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17379)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_45a93c32c3d73347"></a>
## `redisCreateSSLContextWithOptions`

Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. This is a more extensible version of redisCreateSSLContext().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@redisSSLOptions` | Redis connection options: endpoint, connection flags, timeout and callback-related settings. † |
| `error` | `@redisSSLContextError` | Receives the reason TLS-context creation failed. † |

**LMX result type:** `@redisSSLContext`.

```c
redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )
```

**Native result:** `redisSSLContext *`.

**Call shape [`redisCreateSSLContextWithOptions`](../db.lm2#L18524):**

```lm2
db\redis\hiredis\redisCreateSSLContextWithOptions(input_options input_error)
```

<details>
<summary>Details from the library documentation</summary>

options contains a structure of SSL options to use.

If error is non-null, it will be populated in case the context creation fails
(returning a NULL).

</details>

**C implementation:** [ssl.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-312)

Source: [hiredis_ssl.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-144) · [LMX adapter: db.lm2:18514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18514) · [hiredis_ssl.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-153) · [LMX adapter: db.lm2:18514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18514) · [hiredis_ssl.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-144) · [LMX adapter: db.lm2:18514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18514)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_955be16b68d646f4"></a>
## `redisEnableKeepAlive`

Enable connection KeepAlive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisEnableKeepAlive ( redisContext * c )
```

**Native result:** `int`.

**Call shape [`redisEnableKeepAlive`](../db.lm2#L19863):**

```lm2
db\redis\hiredis\redisEnableKeepAlive(input_c)
```

**C implementation:** [hiredis.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-962)

Source: [hiredis.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-961) · [hiredis.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-325) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:325 (hiredis: redisEnableKeepAlive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-325) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)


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

**Call shape [`redisEnableKeepAliveWithInterval`](../db.lm2#L18327):**

```lm2
db\redis\hiredis\redisEnableKeepAliveWithInterval(input_c input_interval)
```

**C implementation:** [hiredis.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-957)

Source: [hiredis.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-326) · [LMX adapter: db.lm2:18320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18320)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:326 (hiredis: redisEnableKeepAliveWithInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-326) · [LMX adapter: db.lm2:18320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18320)


<a id="method-capi_2d3cb82f2fc80432"></a>
## `redisFormatCommand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@@char` | Receives the newly formatted Redis protocol command buffer. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int redisFormatCommand ( char * * target , const char * format , ... )
```

**Native result:** `int`.

**Call form `redisFormatCommand`:** variadic arguments require a finite typed specialization

**C implementation:** [hiredis.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-572)

Source: [hiredis.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-141) · [LMX description: databases_hiredis.lmx:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-367)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:141 (hiredis: redisFormatCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-141) · [LMX description: databases_hiredis.lmx:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-367)


<a id="method-capi_b605fa0d5546549d"></a>
## `redisFormatCommandArgv`

Format a command according to the Redis protocol. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@@char` | Receives the newly formatted Redis protocol command buffer. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const: @@char` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const: @size_t` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `longlong`.

```c
long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `long long`.

**Call shape [`redisFormatCommandArgv`](../db.lm2#L18558):**

```lm2
db\redis\hiredis\redisFormatCommandArgv(input_target input_argc input_argv input_argvlen)
```

**C implementation:** [hiredis.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-649)

Source: [hiredis.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-644) · [hiredis.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-142) · [LMX adapter: db.lm2:18544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18544) · [hiredis.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-644)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:142 (hiredis: redisFormatCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-142) · [LMX adapter: db.lm2:18544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18544)


<a id="method-capi_4a84191e1a0e863d"></a>
## `redisFormatSdsCommandArgv`

Format a command according to the Redis protocol using an sds string and sdscatfmt for the processing of arguments. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@sds` | Redis dynamic string containing character data and a stored length. † |
| `argc` | `int` | Number of arguments in the Redis command vector, including the command name. † |
| `argv` | `const: @@char` | Redis command argument byte strings in protocol order, beginning with the command name. † |
| `argvlen` | `const: @size_t` | Length or extent of the data referenced by `argv`. † |

**LMX result type:** `longlong`.

```c
long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `long long`.

**Call shape [`redisFormatSdsCommandArgv`](../db.lm2#L18634):**

```lm2
db\redis\hiredis\redisFormatSdsCommandArgv(input_target input_argc input_argv input_argvlen)
```

**C implementation:** [hiredis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-593)

Source: [hiredis.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-587) · [hiredis.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-143) · [LMX adapter: db.lm2:18620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18620) · [hiredis.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:143 (hiredis: redisFormatSdsCommandArgv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-143) · [LMX adapter: db.lm2:18620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18620)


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

Supply a Redis host and port or a Unix socket. The default address is 127.0.0.1:6379. Example license — BSD-3-Clause.

**Call shape [`redisFree`](../db.lm2#L19900):**

```lm2
db\redis\hiredis\redisFree(input_c)
```

**C implementation:** [hiredis.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-737)

Source: [hiredis.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-328) · [LMX adapter: db.lm2:19896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19896) · [example.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample.c&lang=en#line-83)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:328 (hiredis: redisFree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-328) · [LMX adapter: db.lm2:19896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19896)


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

**Call shape [`redisFreeCommand`](../db.lm2#L19699):**

```lm2
db\redis\hiredis\redisFreeCommand(input_cmd)
```

**C implementation:** [hiredis.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-687)

Source: [hiredis.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-144) · [LMX adapter: db.lm2:19695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19695)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:144 (hiredis: redisFreeCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-144) · [LMX adapter: db.lm2:19695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19695)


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

**Call shape [`redisFreeKeepFd`](../db.lm2#L19892):**

```lm2
db\redis\hiredis\redisFreeKeepFd(input_c)
```

**C implementation:** [hiredis.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-764)

Source: [hiredis.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-329) · [LMX adapter: db.lm2:19887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19887)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:329 (hiredis: redisFreeKeepFd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-329) · [LMX adapter: db.lm2:19887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19887)


<a id="method-capi_fbc98851836ec6dd"></a>
## `redisFreeSSLContext`

Free a previously created OpenSSL context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `redis_ssl_ctx` | `@redisSSLContext` | Redis TLS configuration context with certificate trust, client credentials and server-name settings. † |

```c
void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )
```

**Native result:** `void`.

**Call shape [`redisFreeSSLContext`](../db.lm2#L19956):**

```lm2
db\redis\hiredis\redisFreeSSLContext(input_redis_ssl_ctx)
```

**C implementation:** [ssl.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-228)

Source: [hiredis_ssl.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-156) · [LMX adapter: db.lm2:19950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19950) · [hiredis_ssl.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-159) · [LMX adapter: db.lm2:19950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19950) · [hiredis_ssl.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-156) · [LMX adapter: db.lm2:19950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19950)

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

**Call shape [`redisFreeSdsCommand`](../db.lm2#L20019):**

```lm2
db\redis\hiredis\redisFreeSdsCommand(input_cmd)
```

<a id="worked-capi_4b805eb7ae50ca2a"></a>
**LMX example · `redisFreeSdsCommand`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    db\redis\hiredis\redisFreeSdsCommand(cmd)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `redisFreeSdsCommand`.

**C implementation:** [hiredis.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-640)

Source: [hiredis.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-145) · [LMX adapter: db.lm2:20015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20015)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:145 (hiredis: redisFreeSdsCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-145) · [LMX adapter: db.lm2:20015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20015)


<a id="method-capi_f7ac7d2f306ce3e6"></a>
## `redisGetReply`

In a blocking context, this function first checks if there are unconsumed replies to return and returns one if so. Otherwise, it flushes the output buffer to the socket and reads until it has a reply. In a non-blocking context, it will return unconsumed replies until there are no more.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `reply` | `@@` | Receives the parsed Redis RESP reply object. † |

**LMX result type:** `int`.

```c
int redisGetReply ( redisContext * c , void * * reply )
```

**Native result:** `int`.

**Call shape [`redisGetReply`](../db.lm2#L18444):**

```lm2
db\redis\hiredis\redisGetReply(input_c input_reply)
```

**C implementation:** [hiredis.c:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1073)

Source: [hiredis.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-333) · [LMX adapter: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18434) · [hiredis.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-337) · [LMX adapter: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18434) · [hiredis.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-333) · [LMX adapter: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18434)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:337 (hiredis: redisGetReply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-337) · [LMX adapter: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18434)


<a id="method-capi_fa0c23fefdb1d5e7"></a>
## `redisGetReplyFromReader`

Get a reply from our reader or set an error in the context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `reply` | `@@` | Receives the parsed Redis RESP reply object. † |

**LMX result type:** `int`.

```c
int redisGetReplyFromReader ( redisContext * c , void * * reply )
```

**Native result:** `int`.

**Call shape [`redisGetReplyFromReader`](../db.lm2#L18451):**

```lm2
db\redis\hiredis\redisGetReplyFromReader(input_c input_reply)
```

**C implementation:** [hiredis.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1052)

Source: [hiredis.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1051) · [hiredis.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-338) · [LMX adapter: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18434) · [hiredis.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1051)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:338 (hiredis: redisGetReplyFromReader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-338) · [LMX adapter: db.lm2:18434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18434)


<a id="method-capi_5b6ff81e5e32a64c"></a>
## `redisInitOpenSSL`

Helper function to initialize the OpenSSL library.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int redisInitOpenSSL ( void )
```

**Native result:** `int`.

**Call shape [`redisInitOpenSSL`](../db.lm2#L19122):**

```lm2
db\redis\hiredis\redisInitOpenSSL()
```

<details>
<summary>Details from the library documentation</summary>

OpenSSL requires one-time initialization before it can be used. Callers should
call this function only once, and only if OpenSSL is not directly initialized
elsewhere.

</details>

**C implementation:** [ssl.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-188)

Source: [hiredis_ssl.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-108) · [LMX adapter: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19116) · [hiredis_ssl.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-115) · [LMX adapter: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_881242c51dc4465a"></a>
## `redisInitiateSSL`

Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `ssl` | `@struct_ssl_st` | OpenSSL session object used to secure this Redis connection. † |

**LMX result type:** `int`.

```c
int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )
```

**Native result:** `int`.

**Call shape [`redisInitiateSSL`](../db.lm2#L18464):**

```lm2
db\redis\hiredis\redisInitiateSSL(input_c input_ssl)
```

**C implementation:** [ssl.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-499)

Source: [hiredis_ssl.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-171) · [LMX adapter: db.lm2:18456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18456) · [hiredis_ssl.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-175) · [LMX adapter: db.lm2:18456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18456) · [hiredis_ssl.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-171) · [LMX adapter: db.lm2:18456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18456)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_bbf6dab8cef20c5c"></a>
## `redisInitiateSSLWithContext`

Initiate SSL on an existing redisContext.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `redis_ssl_ctx` | `@redisSSLContext` | Redis TLS configuration context with certificate trust, client credentials and server-name settings. † |

**LMX result type:** `int`.

```c
int redisInitiateSSLWithContext ( redisContext * c , redisSSLContext * redis_ssl_ctx )
```

**Native result:** `int`.

**Call shape [`redisInitiateSSLWithContext`](../db.lm2#L18429):**

```lm2
db\redis\hiredis\redisInitiateSSLWithContext(input_c input_redis_ssl_ctx)
```

<details>
<summary>Details from the library documentation</summary>

This is similar to redisInitiateSSL() but does not require the caller
to directly interact with OpenSSL, and instead uses a redisSSLContext
previously created using redisCreateSSLContext().

A wrapper around redisSSLConnect() for users who use redisSSLContext and don't
manage their own SSL objects.

</details>

**C implementation:** [ssl.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-508)

Source: [ssl.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-503) · [hiredis_ssl.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-161) · [LMX adapter: db.lm2:18420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18420) · [hiredis_ssl.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-169) · [LMX adapter: db.lm2:18420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18420) · [ssl.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-503) · [hiredis_ssl.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-161) · [LMX adapter: db.lm2:18420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18420)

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

**Call shape [`redisIvykisAddRead`](../db.lm2#L19419):**

```lm2
db\redis\hiredis\redisIvykisAddRead(input_privdata)
```

**Implementation in header:** [ivykis.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-22) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ivykis.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-22) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisIvykisAddWrite`](../db.lm2#L19424):**

```lm2
db\redis\hiredis\redisIvykisAddWrite(input_privdata)
```

**Implementation in header:** [ivykis.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-32) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ivykis.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-32) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisIvykisAttach`](../db.lm2#L19780):**

```lm2
db\redis\hiredis\redisIvykisAttach(input_ac)
```

**Implementation in header:** [ivykis.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-49) · [LMX adapter: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19775)

Source: [ivykis.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-49) · [LMX adapter: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19775)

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

**Call shape [`redisIvykisCleanup`](../db.lm2#L19429):**

```lm2
db\redis\hiredis\redisIvykisCleanup(input_privdata)
```

**Implementation in header:** [ivykis.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-42) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ivykis.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-42) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisIvykisDelRead`](../db.lm2#L19434):**

```lm2
db\redis\hiredis\redisIvykisDelRead(input_privdata)
```

**Implementation in header:** [ivykis.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-27) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ivykis.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-27) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisIvykisDelWrite`](../db.lm2#L19439):**

```lm2
db\redis\hiredis\redisIvykisDelWrite(input_privdata)
```

**Implementation in header:** [ivykis.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-37) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [ivykis.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-37) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisIvykisReadEvent`](../db.lm2#L19353):**

```lm2
db\redis\hiredis\redisIvykisReadEvent(input_arg)
```

**Implementation in header:** [ivykis.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-12) · [LMX adapter: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19349)

Source: [ivykis.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-12) · [LMX adapter: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19349)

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

**Call shape [`redisIvykisWriteEvent`](../db.lm2#L19358):**

```lm2
db\redis\hiredis\redisIvykisWriteEvent(input_arg)
```

**Implementation in header:** [ivykis.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-17) · [LMX adapter: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19349)

Source: [ivykis.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fivykis.h&lang=en#line-17) · [LMX adapter: db.lm2:19349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19349)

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

**Call shape [`redisKeepAlive`](../db.lm2#L18333):**

```lm2
db\redis\hiredis\redisKeepAlive(input_c input_interval)
```

**C implementation:** [net.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-201)

Source: [net.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-51) · [LMX adapter: db.lm2:18320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18320)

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

**Call shape [`redisLibevAddRead`](../db.lm2#L19444):**

```lm2
db\redis\hiredis\redisLibevAddRead(input_privdata)
```

**Implementation in header:** [libev.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-67) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libev.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-67) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibevAddWrite`](../db.lm2#L19449):**

```lm2
db\redis\hiredis\redisLibevAddWrite(input_privdata)
```

**Implementation in header:** [libev.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-89) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libev.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-89) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibevAttach`](../db.lm2#L19660):**

```lm2
db\redis\hiredis\redisLibevAttach(input_ac)
```

<a id="worked-capi_d697c81ed25abb1d"></a>
**LMX example · `redisLibevAttach`**

Compare the result of `redisLibevAttach` with a reference value `expected` of the same type.

```lm2
int: observed := db\redis\hiredis\redisLibevAttach(ac)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [libev.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-151) · [LMX adapter: db.lm2:19654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19654)

Source: [libev.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-151) · [LMX adapter: db.lm2:19654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19654)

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

**Call shape [`redisLibevCleanup`](../db.lm2#L19454):**

```lm2
db\redis\hiredis\redisLibevCleanup(input_privdata)
```

**Implementation in header:** [libev.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-119) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libev.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-119) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibevDelRead`](../db.lm2#L19459):**

```lm2
db\redis\hiredis\redisLibevDelRead(input_privdata)
```

**Implementation in header:** [libev.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-78) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libev.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-78) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibevDelWrite`](../db.lm2#L19464):**

```lm2
db\redis\hiredis\redisLibevDelWrite(input_privdata)
```

**Implementation in header:** [libev.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-100) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libev.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-100) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibevReadEvent`](../db.lm2#L17705):**

```lm2
db\redis\hiredis\redisLibevReadEvent(input_watcher input_revents)
```

**Implementation in header:** [libev.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-47) · [LMX adapter: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17699)

Source: [libev.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-47) · [LMX adapter: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17699)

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

**Call shape [`redisLibevSetTimeout`](../db.lm2#L17816):**

```lm2
db\redis\hiredis\redisLibevSetTimeout(input_privdata input_tv)
```

**Implementation in header:** [libev.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-136) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

Source: [libev.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-136) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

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

**Call shape [`redisLibevStopTimer`](../db.lm2#L19469):**

```lm2
db\redis\hiredis\redisLibevStopTimer(input_privdata)
```

**Implementation in header:** [libev.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-111) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libev.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-111) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibevTimeout`](../db.lm2#L17722):**

```lm2
db\redis\hiredis\redisLibevTimeout(input_timer input_revents)
```

**Implementation in header:** [libev.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-127) · [LMX adapter: db.lm2:17716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17716)

Source: [libev.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-127) · [LMX adapter: db.lm2:17716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17716)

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

**Call shape [`redisLibevWriteEvent`](../db.lm2#L17711):**

```lm2
db\redis\hiredis\redisLibevWriteEvent(input_watcher input_revents)
```

**Implementation in header:** [libev.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-57) · [LMX adapter: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17699)

Source: [libev.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibev.h&lang=en#line-57) · [LMX adapter: db.lm2:17699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17699)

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

**Call shape [`redisLibeventAddRead`](../db.lm2#L19474):**

```lm2
db\redis\hiredis\redisLibeventAddRead(input_privdata)
```

**Implementation in header:** [libevent.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-106) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libevent.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-106) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibeventAddWrite`](../db.lm2#L19479):**

```lm2
db\redis\hiredis\redisLibeventAddWrite(input_privdata)
```

**Implementation in header:** [libevent.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-114) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libevent.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-114) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibeventAttach`](../db.lm2#L18161):**

```lm2
db\redis\hiredis\redisLibeventAttach(input_ac input_base)
```

**Implementation in header:** [libevent.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-146) · [LMX adapter: db.lm2:18154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18154)

Source: [libevent.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-146) · [LMX adapter: db.lm2:18154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18154)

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

**Call shape [`redisLibeventCleanup`](../db.lm2#L19484):**

```lm2
db\redis\hiredis\redisLibeventCleanup(input_privdata)
```

**Implementation in header:** [libevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-122) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-122) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibeventDelRead`](../db.lm2#L19489):**

```lm2
db\redis\hiredis\redisLibeventDelRead(input_privdata)
```

**Implementation in header:** [libevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-110) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-110) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibeventDelWrite`](../db.lm2#L19494):**

```lm2
db\redis\hiredis\redisLibeventDelWrite(input_privdata)
```

**Implementation in header:** [libevent.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-118) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libevent.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-118) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibeventDestroy`](../db.lm2#L19915):**

```lm2
db\redis\hiredis\redisLibeventDestroy(input_e)
```

**Implementation in header:** [libevent.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-49) · [LMX adapter: db.lm2:19910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19910)

Source: [libevent.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-49) · [LMX adapter: db.lm2:19910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19910)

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

**Call shape [`redisLibeventHandler`](../db.lm2#L17662):**

```lm2
db\redis\hiredis\redisLibeventHandler(input_fd input_event input_arg)
```

**Implementation in header:** [libevent.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-53) · [LMX adapter: db.lm2:17654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17654)

Source: [libevent.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-53) · [LMX adapter: db.lm2:17654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17654)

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

**Call shape [`redisLibeventSetTimeout`](../db.lm2#L17823):**

```lm2
db\redis\hiredis\redisLibeventSetTimeout(input_privdata input_tv)
```

**Implementation in header:** [libevent.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-138) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

Source: [libevent.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-138) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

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

**Call shape [`redisLibeventUpdate`](../db.lm2#L17775):**

```lm2
db\redis\hiredis\redisLibeventUpdate(input_privdata input_flag input_isRemove)
```

**Implementation in header:** [libevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-82) · [LMX adapter: db.lm2:17767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17767)

Source: [libevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibevent.h&lang=en#line-82) · [LMX adapter: db.lm2:17767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17767)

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

**Call shape [`redisLibhvAddRead`](../db.lm2#L19499):**

```lm2
db\redis\hiredis\redisLibhvAddRead(input_privdata)
```

**Implementation in header:** [libhv.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-25) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libhv.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-25) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibhvAddWrite`](../db.lm2#L19504):**

```lm2
db\redis\hiredis\redisLibhvAddWrite(input_privdata)
```

**Implementation in header:** [libhv.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-35) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libhv.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-35) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibhvAttach`](../db.lm2#L18043):**

```lm2
db\redis\hiredis\redisLibhvAttach(input_ac input_loop)
```

**Implementation in header:** [libhv.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-87) · [LMX adapter: db.lm2:18036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18036)

Source: [libhv.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-87) · [LMX adapter: db.lm2:18036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18036)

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

**Call shape [`redisLibhvCleanup`](../db.lm2#L19509):**

```lm2
db\redis\hiredis\redisLibhvCleanup(input_privdata)
```

**Implementation in header:** [libhv.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-45) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libhv.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-45) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibhvDelRead`](../db.lm2#L19514):**

```lm2
db\redis\hiredis\redisLibhvDelRead(input_privdata)
```

**Implementation in header:** [libhv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-30) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libhv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-30) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibhvDelWrite`](../db.lm2#L19519):**

```lm2
db\redis\hiredis\redisLibhvDelWrite(input_privdata)
```

**Implementation in header:** [libhv.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-40) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libhv.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-40) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibhvHandleEvents`](../db.lm2#L19750):**

```lm2
db\redis\hiredis\redisLibhvHandleEvents(input_io)
```

**Implementation in header:** [libhv.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-13) · [LMX adapter: db.lm2:19746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19746)

Source: [libhv.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-13) · [LMX adapter: db.lm2:19746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19746)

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

**Call shape [`redisLibhvSetTimeout`](../db.lm2#L17830):**

```lm2
db\redis\hiredis\redisLibhvSetTimeout(input_privdata input_tv)
```

**Implementation in header:** [libhv.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-62) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

Source: [libhv.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-62) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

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

**Call shape [`redisLibhvTimeout`](../db.lm2#L19770):**

```lm2
db\redis\hiredis\redisLibhvTimeout(input_timer)
```

**Implementation in header:** [libhv.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-57) · [LMX adapter: db.lm2:19766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19766)

Source: [libhv.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibhv.h&lang=en#line-57) · [LMX adapter: db.lm2:19766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19766)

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

**Call shape [`redisLibsdeventAddRead`](../db.lm2#L19629):**

```lm2
db\redis\hiredis\redisLibsdeventAddRead(input_userdata)
```

**Implementation in header:** [libsdevent.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-66) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

Source: [libsdevent.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-66) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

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

**Call shape [`redisLibsdeventAddWrite`](../db.lm2#L19634):**

```lm2
db\redis\hiredis\redisLibsdeventAddWrite(input_userdata)
```

**Implementation in header:** [libsdevent.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-94) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

Source: [libsdevent.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-94) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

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

**Call shape [`redisLibsdeventAttach`](../db.lm2#L18173):**

```lm2
db\redis\hiredis\redisLibsdeventAttach(input_ac input_event)
```

**Implementation in header:** [libsdevent.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-147) · [LMX adapter: db.lm2:18166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18166)

Source: [libsdevent.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-147) · [LMX adapter: db.lm2:18166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18166)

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

**Call shape [`redisLibsdeventCleanup`](../db.lm2#L19639):**

```lm2
db\redis\hiredis\redisLibsdeventCleanup(input_userdata)
```

**Implementation in header:** [libsdevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-122) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

Source: [libsdevent.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-122) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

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

**Call shape [`redisLibsdeventDelRead`](../db.lm2#L19644):**

```lm2
db\redis\hiredis\redisLibsdeventDelRead(input_userdata)
```

**Implementation in header:** [libsdevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-82) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

Source: [libsdevent.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-82) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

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

**Call shape [`redisLibsdeventDelWrite`](../db.lm2#L19649):**

```lm2
db\redis\hiredis\redisLibsdeventDelWrite(input_userdata)
```

**Implementation in header:** [libsdevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-110) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

Source: [libsdevent.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-110) · [LMX adapter: db.lm2:19625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19625)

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

**Call shape [`redisLibsdeventDestroy`](../db.lm2#L19925):**

```lm2
db\redis\hiredis\redisLibsdeventDestroy(input_e)
```

**Implementation in header:** [libsdevent.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-20) · [LMX adapter: db.lm2:19920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19920)

Source: [libsdevent.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-20) · [LMX adapter: db.lm2:19920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19920)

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

**Call shape [`redisLibsdeventHandler`](../db.lm2#L18589):**

```lm2
db\redis\hiredis\redisLibsdeventHandler(input_s input_fd input_event input_userdata)
```

**Implementation in header:** [libsdevent.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-39) · [LMX adapter: db.lm2:18578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18578)

Source: [libsdevent.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-39) · [LMX adapter: db.lm2:18578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18578)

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

**Call shape [`redisLibsdeventSetTimeout`](../db.lm2#L17855):**

```lm2
db\redis\hiredis\redisLibsdeventSetTimeout(input_userdata input_tv)
```

**Implementation in header:** [libsdevent.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-136) · [LMX adapter: db.lm2:17848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17848)

Source: [libsdevent.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-136) · [LMX adapter: db.lm2:17848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17848)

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

**Call shape [`redisLibsdeventTimeoutHandler`](../db.lm2#L18603):**

```lm2
db\redis\hiredis\redisLibsdeventTimeoutHandler(input_s input_usec input_userdata)
```

**Implementation in header:** [libsdevent.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-31) · [LMX adapter: db.lm2:18594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18594)

Source: [libsdevent.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibsdevent.h&lang=en#line-31) · [LMX adapter: db.lm2:18594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18594)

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

**Call shape [`redisLibuvAddRead`](../db.lm2#L19524):**

```lm2
db\redis\hiredis\redisLibuvAddRead(input_privdata)
```

**Implementation in header:** [libuv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-30) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libuv.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-30) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibuvAddWrite`](../db.lm2#L19529):**

```lm2
db\redis\hiredis\redisLibuvAddWrite(input_privdata)
```

**Implementation in header:** [libuv.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-56) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libuv.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-56) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibuvAttach`](../db.lm2#L18185):**

```lm2
db\redis\hiredis\redisLibuvAttach(input_ac input_loop)
```

**Implementation in header:** [libuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-141) · [LMX adapter: db.lm2:18178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18178)

Source: [libuv.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-141) · [LMX adapter: db.lm2:18178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18178)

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

**Call shape [`redisLibuvCleanup`](../db.lm2#L19534):**

```lm2
db\redis\hiredis\redisLibuvCleanup(input_privdata)
```

**Implementation in header:** [libuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-130) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libuv.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-130) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibuvDelRead`](../db.lm2#L19539):**

```lm2
db\redis\hiredis\redisLibuvDelRead(input_privdata)
```

**Implementation in header:** [libuv.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-43) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libuv.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-43) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibuvDelWrite`](../db.lm2#L19544):**

```lm2
db\redis\hiredis\redisLibuvDelWrite(input_privdata)
```

**Implementation in header:** [libuv.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-69) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [libuv.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-69) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisLibuvPoll`](../db.lm2#L18678):**

```lm2
db\redis\hiredis\redisLibuvPoll(input_handle input_status input_events)
```

**Implementation in header:** [libuv.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-17) · [LMX adapter: db.lm2:18670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18670)

Source: [libuv.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-17) · [LMX adapter: db.lm2:18670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18670)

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

**Call shape [`redisLibuvSetTimeout`](../db.lm2#L17837):**

```lm2
db\redis\hiredis\redisLibuvSetTimeout(input_privdata input_tv)
```

**Implementation in header:** [libuv.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-114) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

Source: [libuv.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-114) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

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

**Call shape [`redisLibuvTimeout`](../db.lm2#L18689):**

```lm2
db\redis\hiredis\redisLibuvTimeout(input_timer input_status)
```

**Implementation in header:** [libuv.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-105) · [LMX adapter: db.lm2:18683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18683)

Source: [libuv.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Flibuv.h&lang=en#line-105) · [LMX adapter: db.lm2:18683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18683)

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

**Call shape [`redisMacOSAddRead`](../db.lm2#L19549):**

```lm2
db\redis\hiredis\redisMacOSAddRead(input_privdata)
```

**Implementation in header:** [macosx.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-63) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [macosx.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-63) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisMacOSAddWrite`](../db.lm2#L19554):**

```lm2
db\redis\hiredis\redisMacOSAddWrite(input_privdata)
```

**Implementation in header:** [macosx.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-73) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [macosx.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-73) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisMacOSAsyncCallback`](../db.lm2#L17255):**

```lm2
db\redis\hiredis\redisMacOSAsyncCallback(input_s input_callbackType input_address input_data input_info)
```

**Implementation in header:** [macosx.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-88) · [LMX adapter: db.lm2:17243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17243)

Source: [macosx.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-88) · [LMX adapter: db.lm2:17243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17243)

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

**Call shape [`redisMacOSAttach`](../db.lm2#L18004):**

```lm2
db\redis\hiredis\redisMacOSAttach(input_redisAsyncCtx input_runLoop)
```

**Implementation in header:** [macosx.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-105) · [LMX adapter: db.lm2:17997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17997)

Source: [macosx.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-105) · [LMX adapter: db.lm2:17997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17997)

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

**Call shape [`redisMacOSCleanup`](../db.lm2#L19559):**

```lm2
db\redis\hiredis\redisMacOSCleanup(input_privdata)
```

**Implementation in header:** [macosx.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-83) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [macosx.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-83) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisMacOSDelRead`](../db.lm2#L19564):**

```lm2
db\redis\hiredis\redisMacOSDelRead(input_privdata)
```

**Implementation in header:** [macosx.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-68) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [macosx.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-68) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisMacOSDelWrite`](../db.lm2#L19569):**

```lm2
db\redis\hiredis\redisMacOSDelWrite(input_privdata)
```

**Implementation in header:** [macosx.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-78) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [macosx.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fmacosx.h&lang=en#line-78) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisModuleAddRead`](../db.lm2#L19574):**

```lm2
db\redis\hiredis\redisModuleAddRead(input_privdata)
```

**Implementation in header:** [redismoduleapi.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-36) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [redismoduleapi.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-36) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisModuleAddWrite`](../db.lm2#L19579):**

```lm2
db\redis\hiredis\redisModuleAddWrite(input_privdata)
```

**Implementation in header:** [redismoduleapi.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-52) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [redismoduleapi.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-52) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisModuleAttach`](../db.lm2#L18031):**

```lm2
db\redis\hiredis\redisModuleAttach(input_ac input_module_ctx)
```

**Implementation in header:** [redismoduleapi.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-113) · [LMX adapter: db.lm2:18023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18023)

Source: [redismoduleapi.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-113) · [LMX adapter: db.lm2:18023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18023)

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

**Call shape [`redisModuleCleanup`](../db.lm2#L19584):**

```lm2
db\redis\hiredis\redisModuleCleanup(input_privdata)
```

**Implementation in header:** [redismoduleapi.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-76) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [redismoduleapi.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-76) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_512bbb171abeae85"></a>
## `redisModuleCompatibilityCheck`

Check if Redis version is compatible with the adapter.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
static inline int redisModuleCompatibilityCheck ( void )
```

**Native result:** `int`.

**Call shape [`redisModuleCompatibilityCheck`](../db.lm2#L19128):**

```lm2
db\redis\hiredis\redisModuleCompatibilityCheck()
```

**Implementation in header:** [redismoduleapi.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-103) · [LMX adapter: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19116)

Source: [redismoduleapi.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-102) · [LMX adapter: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19116) · [redismoduleapi.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-103) · [LMX adapter: db.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19116)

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

**Call shape [`redisModuleDelRead`](../db.lm2#L19589):**

```lm2
db\redis\hiredis\redisModuleDelRead(input_privdata)
```

**Implementation in header:** [redismoduleapi.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-44) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [redismoduleapi.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-44) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisModuleDelWrite`](../db.lm2#L19594):**

```lm2
db\redis\hiredis\redisModuleDelWrite(input_privdata)
```

**Implementation in header:** [redismoduleapi.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-60) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [redismoduleapi.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-60) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisModuleReadEvent`](../db.lm2#L17687):**

```lm2
db\redis\hiredis\redisModuleReadEvent(input_fd input_privdata input_mask)
```

**Implementation in header:** [redismoduleapi.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-20) · [LMX adapter: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17679)

Source: [redismoduleapi.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-20) · [LMX adapter: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17679)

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

**Call shape [`redisModuleSetTimeout`](../db.lm2#L17844):**

```lm2
db\redis\hiredis\redisModuleSetTimeout(input_privdata input_tv)
```

**Implementation in header:** [redismoduleapi.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-92) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

Source: [redismoduleapi.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-92) · [LMX adapter: db.lm2:17809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17809)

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

**Call shape [`redisModuleStopTimer`](../db.lm2#L19599):**

```lm2
db\redis\hiredis\redisModuleStopTimer(input_privdata)
```

**Implementation in header:** [redismoduleapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-68) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

Source: [redismoduleapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-68) · [LMX adapter: db.lm2:19390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19390)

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

**Call shape [`redisModuleTimeout`](../db.lm2#L17762):**

```lm2
db\redis\hiredis\redisModuleTimeout(input_ctx input_privdata)
```

**Implementation in header:** [redismoduleapi.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-84) · [LMX adapter: db.lm2:17756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17756)

Source: [redismoduleapi.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-84) · [LMX adapter: db.lm2:17756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17756)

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

**Call shape [`redisModuleWriteEvent`](../db.lm2#L17694):**

```lm2
db\redis\hiredis\redisModuleWriteEvent(input_fd input_privdata input_mask)
```

**Implementation in header:** [redismoduleapi.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-28) · [LMX adapter: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17679)

Source: [redismoduleapi.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fredismoduleapi.h&lang=en#line-28) · [LMX adapter: db.lm2:17679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17679)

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

**Call shape [`redisNetClose`](../db.lm2#L19905):**

```lm2
db\redis\hiredis\redisNetClose(input_c)
```

**C implementation:** [net.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-76)

Source: [net.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-40) · [LMX adapter: db.lm2:19896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19896)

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

**Call shape [`redisNetRead`](../db.lm2#L18378):**

```lm2
db\redis\hiredis\redisNetRead(input_c input_buf input_bufcap)
```

**C implementation:** [net.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-83)

Source: [net.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-41) · [LMX adapter: db.lm2:18369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18369)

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

**Call shape [`redisNetWrite`](../db.lm2#L19883):**

```lm2
db\redis\hiredis\redisNetWrite(input_c)
```

**C implementation:** [net.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-105)

Source: [net.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-42) · [LMX adapter: db.lm2:19878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19878)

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

**Call shape [`redisPollAddRead`](../db.lm2#L19366):**

```lm2
db\redis\hiredis\redisPollAddRead(input_data)
```

**Implementation in header:** [poll.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-129) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

Source: [poll.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-129) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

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

**Call shape [`redisPollAddWrite`](../db.lm2#L19371):**

```lm2
db\redis\hiredis\redisPollAddWrite(input_data)
```

**Implementation in header:** [poll.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-139) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

Source: [poll.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-139) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**Call shape [`redisPollAttach`](../db.lm2#L19785):**

```lm2
db\redis\hiredis\redisPollAttach(input_ac)
```

**Implementation in header:** [poll.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-166) · [LMX adapter: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19775)

Source: [poll.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-166) · [LMX adapter: db.lm2:19775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19775) · [example-poll.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-52)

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

**Call shape [`redisPollCleanup`](../db.lm2#L19376):**

```lm2
db\redis\hiredis\redisPollCleanup(input_data)
```

**Implementation in header:** [poll.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-149) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

Source: [poll.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-149) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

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

**Call shape [`redisPollDelRead`](../db.lm2#L19381):**

```lm2
db\redis\hiredis\redisPollDelRead(input_data)
```

**Implementation in header:** [poll.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-134) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

Source: [poll.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-134) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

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

**Call shape [`redisPollDelWrite`](../db.lm2#L19386):**

```lm2
db\redis\hiredis\redisPollDelWrite(input_data)
```

**Implementation in header:** [poll.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-144) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

Source: [poll.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-144) · [LMX adapter: db.lm2:19362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19362)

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

**Call shape [`redisPollGetNow`](../db.lm2#L19104):**

```lm2
db\redis\hiredis\redisPollGetNow()
```

<a id="worked-capi_747b5fe698787578"></a>
**LMX example · `redisPollGetNow`**

Measure how far the result of `redisPollGetNow` lies from `reference`.

```lm2
double: observed := db\redis\hiredis\redisPollGetNow()
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [poll.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-34) · [LMX adapter: db.lm2:19099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19099)

Source: [poll.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-34) · [LMX adapter: db.lm2:19099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19099)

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

**Call shape [`redisPollScheduleTimer`](../db.lm2#L17805):**

```lm2
db\redis\hiredis\redisPollScheduleTimer(input_data input_tv)
```

**Implementation in header:** [poll.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-159) · [LMX adapter: db.lm2:17798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17798)

Source: [poll.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-159) · [LMX adapter: db.lm2:17798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_84c7c7d74a5b2376"></a>
## `redisPollTick`

Poll for io, handling any pending callbacks. The timeout argument can be positive to wait for a maximum given time for IO, zero to poll, or negative to wait forever

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `timeout` | `double` | Maximum event-poll wait in seconds. † |

**LMX result type:** `int`.

```c
static int redisPollTick ( redisAsyncContext * ac , double timeout )
```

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

This example uses Redis at 127.0.0.1:6379. The last argument supplies the value for SET. Example license — BSD-3-Clause.

**Call shape [`redisPollTick`](../db.lm2#L18018):**

```lm2
db\redis\hiredis\redisPollTick(input_ac input_timeout)
```

**Implementation in header:** [poll.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-52) · [LMX adapter: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18009)

Source: [poll.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-49) · [LMX adapter: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18009) · [poll.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-52) · [LMX adapter: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18009) · [example-poll.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fhiredis%2Fexamples%2Fexample-poll.c&lang=en#line-59) · [poll.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-49) · [LMX adapter: db.lm2:18009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18009)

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

**Call shape [`redisPollTimevalToDouble`](../db.lm2#L19976):**

```lm2
db\redis\hiredis\redisPollTimevalToDouble(input_tv)
```

**Implementation in header:** [poll.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-28) · [LMX adapter: db.lm2:19970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19970)

Source: [poll.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fpoll.h&lang=en#line-28) · [LMX adapter: db.lm2:19970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19970)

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

**Call shape [`redisReaderCreate`](../db.lm2#L19136):**

```lm2
db\redis\hiredis\redisReaderCreate()
```

**C implementation:** [hiredis.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-707)

Source: [hiredis.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-134) · [LMX adapter: db.lm2:19131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19131)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:134 (hiredis: redisReaderCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-134) · [LMX adapter: db.lm2:19131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19131)


<a id="method-capi_b43120338b695dd9"></a>
## `redisReaderCreateWithFunctions`

Public API for the protocol parser.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `@redisReplyObjectFunctions` | Reply-object constructor/destructor callbacks used by the RESP parser. † |

**LMX result type:** `@redisReader`.

```c
redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )
```

**Native result:** `redisReader *`.

**Call shape [`redisReaderCreateWithFunctions`](../db.lm2#L19945):**

```lm2
db\redis\hiredis\redisReaderCreateWithFunctions(input_fn)
```

<a id="worked-capi_b43120338b695dd9"></a>
**LMX example · `redisReaderCreateWithFunctions`**

Save the address returned by `redisReaderCreateWithFunctions` and check it before accessing the data.

```lm2
@db\redis\hiredis\redisReader: address := db\redis\hiredis\redisReaderCreateWithFunctions(fn)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [read.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-736)

Source: [read.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-120) · [LMX adapter: db.lm2:19939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19939) · [read.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-121) · [LMX adapter: db.lm2:19939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19939) · [read.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-120) · [LMX adapter: db.lm2:19939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19939)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_c5165d3c00919540"></a>
## `redisReaderFeed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@redisReader` | Redis protocol reply parser and its input state. † |
| `buf` | `const: @char` | Next block of RESP wire bytes to feed to the reply parser. † |
| `len` | `size_t` | Number of RESP bytes supplied to the reply parser. † |

**LMX result type:** `int`.

```c
int redisReaderFeed ( redisReader * r , const char * buf , size_t len )
```

**Native result:** `int`.

**Call shape [`redisReaderFeed`](../db.lm2#L18497):**

```lm2
db\redis\hiredis\redisReaderFeed(input_r input_buf input_len)
```

**C implementation:** [read.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-789)

Source: [read.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-123) · [LMX adapter: db.lm2:18488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18488)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)

<a id="scenario-more_data_hiredis_resp"></a>
**Parse a Redis reply in chunks**

Feed the Redis RESP parser an array containing the string name and integer 42. Split the input inside the final number; no complete reply exists until the remaining bytes arrive.

```lm3
include: "../bindings/db.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/databases_hiredis.lm2"

HiredisResp:
    return: int
    run:
        @db\redis\hiredis\redisReader: reader := db\redis\redisReaderCreate()
        @: decoded := 0
        Standard\assert(reader != 0)
        Standard\assert(db\redis\redisReaderFeed(reader, "*2\r\n$4\r\nname\r\n:4", 16) = HiredisNative\REDIS_OK())
        Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded = 0)
        Standard\assert(db\redis\redisReaderFeed(reader, "2\r\n", 3) = HiredisNative\REDIS_OK())
        Standard\assert(db\redis\redisReaderGetReply(reader, @decoded) = HiredisNative\REDIS_OK() && decoded != 0)
        @HiredisNative\Reply: reply := (cast: (@HiredisNative\Reply) decoded)
        Standard\assert(reply\type = HiredisNative\REDIS_REPLY_ARRAY() && reply\elements = 2)
        Standard\assert(reply\element[0]\type = HiredisNative\REDIS_REPLY_STRING() && Standard\strcmp(reply\element[0]\str, "name") = 0)
        Standard\assert(reply\element[1]\type = HiredisNative\REDIS_REPLY_INTEGER() && reply\element[1]\integer = 42)
        db\redis\freeReplyObject(reply)
        db\redis\redisReaderFree(reader)
        Standard\puts("RESP reply: name, 42")
        return: 0
```

The second chunk completes a two-element array with the expected types and values. Freeing the reply recursively releases its elements, then release the parser.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hiredis_resp.lm3&lang=en&ref=main#line-1)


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

**Call shape [`redisReaderFree`](../db.lm2#L19934):**

```lm2
db\redis\hiredis\redisReaderFree(input_r)
```

**C implementation:** [read.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-769)

Source: [read.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-122) · [LMX adapter: db.lm2:19930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19930)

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

**Call shape [`redisReaderGetReply`](../db.lm2#L18509):**

```lm2
db\redis\hiredis\redisReaderGetReply(input_r input_reply)
```

**C implementation:** [read.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.c&lang=en#line-820)

Source: [read.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fread.h&lang=en#line-124) · [LMX adapter: db.lm2:18502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18502)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_44152a5735857fa5"></a>
## `redisReconnect`

Reconnect the given context using the saved information.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |

**LMX result type:** `int`.

```c
int redisReconnect ( redisContext * c )
```

**Native result:** `int`.

**Call shape [`redisReconnect`](../db.lm2#L19869):**

```lm2
db\redis\hiredis\redisReconnect(input_c)
```

<a id="worked-capi_44152a5735857fa5"></a>
**LMX example · `redisReconnect`**

Compare the result of `redisReconnect` with a reference value `expected` of the same type.

```lm2
int: observed := db\redis\hiredis\redisReconnect(c)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

This re-uses the exact same connect options as in the initial connection.
host, ip (or path), timeout and bind address are reused,
flags are used unmodified from the existing context.

Returns REDIS_OK on successful connect or REDIS_ERR otherwise.

</details>

**C implementation:** [hiredis.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-771)

Source: [hiredis.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-312) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845) · [hiredis.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-321) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:321 (hiredis: redisReconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-321) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)


<a id="method-capi_568167b3f322b8d6"></a>
## `redisSSLContextGetError`

Return the error message corresponding with the specified error code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `redisSSLContextError` | Redis TLS-context error code whose description is requested. † |

**LMX result type:** `const: @char`.

```c
const char * redisSSLContextGetError ( redisSSLContextError error )
```

**Native result:** `const char *`.

**Call shape [`redisSSLContextGetError`](../db.lm2#L19334):**

```lm2
db\redis\hiredis\redisSSLContextGetError(input_error)
```

<a id="worked-capi_568167b3f322b8d6"></a>
**LMX example · `redisSSLContextGetError`**

Save the address returned by `redisSSLContextGetError` and check it before accessing the data.

```lm2
const: @char: address := db\redis\hiredis\redisSSLContextGetError(givenError)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

redisSSLContext helper context destruction.

</details>

**C implementation:** [ssl.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-202)

Source: [ssl.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-198) · [hiredis_ssl.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-102) · [LMX adapter: db.lm2:19328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19328) · [hiredis_ssl.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-106) · [LMX adapter: db.lm2:19328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19328) · [ssl.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fssl.c&lang=en#line-198) · [hiredis_ssl.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis_ssl.h&lang=en#line-102) · [LMX adapter: db.lm2:19328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19328)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_689f3fd55904c3b9"></a>
## `redisSetPushCallback`

Set a user provided RESP3 PUSH handler and return any old one set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `fn` | `@redisPushFn` | Handler for unsolicited RESP3 push messages from Redis. † |

**LMX result type:** `@redisPushFn`.

```c
redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )
```

**Native result:** `redisPushFn *`.

**Call shape [`redisSetPushCallback`](../db.lm2#L18415):**

```lm2
db\redis\hiredis\redisSetPushCallback(input_c input_fn)
```

**C implementation:** [hiredis.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-972)

Source: [hiredis.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-971) · [hiredis.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-323) · [LMX adapter: db.lm2:18407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18407) · [hiredis.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-971)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:323 (hiredis: redisSetPushCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-323) · [LMX adapter: db.lm2:18407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18407)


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

**Call shape [`redisSetTcpNoDelay`](../db.lm2#L19874):**

```lm2
db\redis\hiredis\redisSetTcpNoDelay(input_c)
```

**C implementation:** [net.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.c&lang=en#line-255)

Source: [net.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fnet.h&lang=en#line-54) · [LMX adapter: db.lm2:19845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_fab36c0cf739fdb4"></a>
## `redisSetTcpUserTimeout`

Set the socket option TCP_USER_TIMEOUT.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `timeout` | `uint` | TCP user timeout in milliseconds for unacknowledged or unsent connection data. † |

**LMX result type:** `int`.

```c
int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

**Native result:** `int`.

**Call shape [`redisSetTcpUserTimeout`](../db.lm2#L18483):**

```lm2
db\redis\hiredis\redisSetTcpUserTimeout(input_c input_timeout)
```

**C implementation:** [hiredis.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-967)

Source: [hiredis.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-966) · [hiredis.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-327) · [LMX adapter: db.lm2:18469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18469) · [hiredis.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-966)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:327 (hiredis: redisSetTcpUserTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-327) · [LMX adapter: db.lm2:18469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18469)


<a id="method-capi_88032263b64c4a77"></a>
## `redisSetTimeout`

Set read/write timeout on a blocking socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `tv` | `const: struct_timeval` | Timeout interval represented as seconds plus microseconds for the Redis connection/event timer. † |

**LMX result type:** `int`.

```c
int redisSetTimeout ( redisContext * c , const struct timeval tv )
```

**Native result:** `int`.

**Call shape [`redisSetTimeout`](../db.lm2#L18315):**

```lm2
db\redis\hiredis\redisSetTimeout(input_c input_tv)
```

**C implementation:** [hiredis.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-951)

Source: [hiredis.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-950) · [hiredis.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-324) · [LMX adapter: db.lm2:18299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18299) · [hiredis.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-950)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:324 (hiredis: redisSetTimeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-324) · [LMX adapter: db.lm2:18299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18299)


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

**Call shape [`redis_source_add_read`](../db.lm2#L17144):**

```lm2
db\redis\hiredis\redis_source_add_read(input_data)
```

**Implementation in header:** [glib.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-17) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

Source: [glib.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-17) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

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

**Call shape [`redis_source_add_write`](../db.lm2#L17149):**

```lm2
db\redis\hiredis\redis_source_add_write(input_data)
```

**Implementation in header:** [glib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-35) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

Source: [glib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-35) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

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

**Call shape [`redis_source_check`](../db.lm2#L19671):**

```lm2
db\redis\hiredis\redis_source_check(input_source)
```

**Implementation in header:** [glib.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-81) · [LMX adapter: db.lm2:19665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19665)

Source: [glib.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-81) · [LMX adapter: db.lm2:19665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19665)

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

**Call shape [`redis_source_cleanup`](../db.lm2#L17154):**

```lm2
db\redis\hiredis\redis_source_cleanup(input_data)
```

**Implementation in header:** [glib.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-53) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

Source: [glib.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-53) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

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

**Call shape [`redis_source_del_read`](../db.lm2#L17159):**

```lm2
db\redis\hiredis\redis_source_del_read(input_data)
```

**Implementation in header:** [glib.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-26) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

Source: [glib.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-26) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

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

**Call shape [`redis_source_del_write`](../db.lm2#L17164):**

```lm2
db\redis\hiredis\redis_source_del_write(input_data)
```

**Implementation in header:** [glib.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-44) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

Source: [glib.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-44) · [LMX adapter: db.lm2:17140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17140)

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

**Call shape [`redis_source_dispatch`](../db.lm2#L17738):**

```lm2
db\redis\hiredis\redis_source_dispatch(input_source input_callback input_user_data)
```

**Implementation in header:** [glib.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-88) · [LMX adapter: db.lm2:17727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17727)

Source: [glib.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-88) · [LMX adapter: db.lm2:17727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17727)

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

**Call shape [`redis_source_finalize`](../db.lm2#L19680):**

```lm2
db\redis\hiredis\redis_source_finalize(input_source)
```

**Implementation in header:** [glib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-112) · [LMX adapter: db.lm2:19675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19675)

Source: [glib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-112) · [LMX adapter: db.lm2:19675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19675)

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

**Call shape [`redis_source_new`](../db.lm2#L19794):**

```lm2
db\redis\hiredis\redis_source_new(input_ac)
```

**Implementation in header:** [glib.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-123) · [LMX adapter: db.lm2:19789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19789)

Source: [glib.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-123) · [LMX adapter: db.lm2:19789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19789)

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

**Call shape [`redis_source_prepare`](../db.lm2#L17751):**

```lm2
db\redis\hiredis\redis_source_prepare(input_source input_timeout_)
```

**Implementation in header:** [glib.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-72) · [LMX adapter: db.lm2:17743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17743)

Source: [glib.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fadapters%2Fglib.h&lang=en#line-72) · [LMX adapter: db.lm2:17743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17743)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_dbfbe2817adb86ab"></a>
## `redisvAppendCommand`

Write a command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )
```

**Native result:** `int`.

**Call shape [`redisvAppendCommand`](../db.lm2#L18277):**

```lm2
db\redis\hiredis\redisvAppendCommand(input_c input_format input_ap)
```

**C implementation:** [hiredis.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1138)

Source: [hiredis.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-344) · [LMX adapter: db.lm2:18267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18267) · [hiredis.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-346) · [LMX adapter: db.lm2:18267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18267)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:346 (hiredis: redisvAppendCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-346) · [LMX adapter: db.lm2:18267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18267)


<a id="method-capi_22af62533c2900ae"></a>
## `redisvAsyncCommand`

Command functions for an async context. Write the command to the output buffer and register the provided callback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ac` | `@redisAsyncContext` | Asynchronous Redis connection context and its event callbacks. † |
| `fn` | `@redisCallbackFn` | Completion callback invoked with the Redis reply for this command. † |
| `privdata` | `@` | Application-defined context associated with this operation or object. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )
```

**Native result:** `int`.

**Call shape [`redisvAsyncCommand`](../db.lm2#L18093):**

```lm2
db\redis\hiredis\redisvAsyncCommand(input_ac input_fn input_privdata input_format input_ap)
```

**C implementation:** [async.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.c&lang=en#line-970)

Source: [async.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-141) · [LMX adapter: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18078) · [async.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-143) · [LMX adapter: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18078) · [async.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-141) · [LMX adapter: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18078)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: async.h:143 (hiredis: redisvAsyncCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fasync.h&lang=en#line-143) · [LMX adapter: db.lm2:18078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18078)


<a id="method-capi_7574b3cb7b6069d2"></a>
## `redisvCommand`

Issue a command to Redis. In a blocking context, it is identical to calling redisAppendCommand, followed by redisGetReply. The function will return NULL if there was an error in performing the request, otherwise it will return the reply. In a non-blocking context, it is identical to calling only redisAppendCommand and will always return NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@redisContext` | Redis connection context with protocol I/O and connection state. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@`.

```c
void * redisvCommand ( redisContext * c , const char * format , va_list ap )
```

**Native result:** `void *`.

**Call shape [`redisvCommand`](../db.lm2#L18294):**

```lm2
db\redis\hiredis\redisvCommand(input_c input_format input_ap)
```

**C implementation:** [hiredis.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-1211)

Source: [hiredis.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-350) · [LMX adapter: db.lm2:18281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18281) · [hiredis.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-355) · [LMX adapter: db.lm2:18281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18281)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:355 (hiredis: redisvCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-355) · [LMX adapter: db.lm2:18281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18281)


<a id="method-capi_1a0bf8e8a4c09416"></a>
## `redisvFormatCommand`

Functions to format a command according to the protocol.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@@char` | Receives the newly formatted Redis protocol command buffer. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int redisvFormatCommand ( char * * target , const char * format , va_list ap )
```

**Native result:** `int`.

**Call shape [`redisvFormatCommand`](../db.lm2#L18539):**

```lm2
db\redis\hiredis\redisvFormatCommand(input_target input_format input_ap)
```

**C implementation:** [hiredis.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.c&lang=en#line-323)

Source: [hiredis.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-139) · [LMX adapter: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18529) · [hiredis.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-140) · [LMX adapter: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18529) · [hiredis.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-139) · [LMX adapter: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18529)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: hiredis.h:140 (hiredis: redisvFormatCommand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fhiredis.h&lang=en#line-140) · [LMX adapter: db.lm2:18529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18529)


<a id="method-capi_5ea7d1363dddcc81"></a>
## `sdsAllocPtr`

Return the pointer of the actual SDS allocation (normally SDS strings are referenced by the start of the string buffer).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `@`.

```c
void * sdsAllocPtr ( sds s )
```

**Native result:** `void *`.

**Call shape [`sdsAllocPtr`](../db.lm2#L20041):**

```lm2
db\redis\hiredis\sdsAllocPtr(input_s)
```

**C implementation:** [sds.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-290)

Source: [sds.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-288) · [sds.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-270) · [LMX adapter: db.lm2:20034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20034)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:270 (hiredis: sdsAllocPtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-270) · [LMX adapter: db.lm2:20034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20034)


<a id="method-capi_c372b436a49df255"></a>
## `sdsAllocSize`

Return the total size of the allocation of the specifed sds string, including: 1) The sds header before the pointer. 2) The string. 3) The free buffer at the end if any. 4) The implicit null term.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
size_t sdsAllocSize ( sds s )
```

**Native result:** `size_t`.

**Call shape [`sdsAllocSize`](../db.lm2#L20052):**

```lm2
db\redis\hiredis\sdsAllocSize(input_s)
```

<a id="worked-capi_c372b436a49df255"></a>
**LMX example · `sdsAllocSize`**

Compare the result of `sdsAllocSize` with a threshold of 16, including the boundary.

```lm2
size_t: measured := db\redis\hiredis\sdsAllocSize(s)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [sds.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-283)

Source: [sds.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-276) · [sds.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-269) · [LMX adapter: db.lm2:20045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20045)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:269 (hiredis: sdsAllocSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-269) · [LMX adapter: db.lm2:20045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20045)


<a id="method-capi_d65909a53c2109f9"></a>
## `sdsIncrLen`

Increment the sds length and decrements the left free space at the end of the string according to 'incr'. Also set the null term in the new end of the string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `incr` | `int` | Increase applied to the stored string length after writing bytes directly. † |

```c
void sdsIncrLen ( sds s , int incr )
```

**Native result:** `void`.

**Call shape [`sdsIncrLen`](../db.lm2#L18829):**

```lm2
db\redis\hiredis\sdsIncrLen(input_s input_incr)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [sds.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-317)

Source: [sds.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-294) · [sds.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-267) · [LMX adapter: db.lm2:18821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18821) · [sds.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:267 (hiredis: sdsIncrLen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-267) · [LMX adapter: db.lm2:18821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18821)


<a id="method-capi_625857ea8da979dd"></a>
## `sdsMakeRoomFor`

Low level functions exposed to the user API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `addlen` | `size_t` | Additional byte capacity to reserve beyond the current string length. † |

**LMX result type:** `sds`.

```c
sds sdsMakeRoomFor ( sds s , size_t addlen )
```

**Native result:** `sds`.

**Call shape [`sdsMakeRoomFor`](../db.lm2#L18860):**

```lm2
db\redis\hiredis\sdsMakeRoomFor(input_s input_addlen)
```

<details>
<summary>Details from the library documentation</summary>

Enlarge the free space at the end of the sds string so that the caller
is sure that after calling this function can overwrite up to addlen
bytes after the end of the string, plus one more byte for nul term.

Note: this does not change the *length* of the sds string as returned
by sdslen(), but only the free buffer space we have.

</details>

**C implementation:** [sds.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-197)

Source: [sds.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-191) · [sds.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-265) · [LMX adapter: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852) · [sds.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-266) · [LMX adapter: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852) · [sds.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-191) · [sds.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-265) · [LMX adapter: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:266 (hiredis: sdsMakeRoomFor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-266) · [LMX adapter: db.lm2:18852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18852)


<a id="method-capi_0e8553d2517efa63"></a>
## `sdsRemoveFreeSpace`

Reallocate the sds string so that it has no free space at the end. The contained string remains not altered, but next concatenation operations will require a reallocation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `sds`.

```c
sds sdsRemoveFreeSpace ( sds s )
```

**Native result:** `sds`.

**Call shape [`sdsRemoveFreeSpace`](../db.lm2#L20030):**

```lm2
db\redis\hiredis\sdsRemoveFreeSpace(input_s)
```

<details>
<summary>Details from the library documentation</summary>

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

</details>

**C implementation:** [sds.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-250)

Source: [sds.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-244) · [sds.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-268) · [LMX adapter: db.lm2:20023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20023)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:268 (hiredis: sdsRemoveFreeSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-268) · [LMX adapter: db.lm2:20023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20023)


<a id="method-capi_3140008981a5ca51"></a>
## `sdsTest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argc` | `int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |
| `argv` | `@[]@char` | Array of strings to join into one SDS string. † |

**LMX result type:** `int`.

```c
int sdsTest ( int argc , char * argv [ ] )
```

**Native result:** `int`.

**Call shape [`sdsTest`](../db.lm2#L17674):**

```lm2
db\redis\hiredis\sdsTest(input_argc input_argv)
```

Source: [sds.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-281) · [LMX adapter: db.lm2:17667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17667)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:281 (hiredis: sdsTest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-281) · [LMX adapter: db.lm2:17667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17667)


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

**Call shape [`sds_free`](../db.lm2#L19612):**

```lm2
db\redis\hiredis\sds_free(input_ptr)
```

**C implementation:** [sds.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1116)

Source: [sds.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-278) · [LMX adapter: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19603)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:278 (hiredis: sds_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-278) · [LMX adapter: db.lm2:19603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19603)


<a id="method-capi_1195bd3f70855df0"></a>
## `sds_malloc`

Export the allocator used by SDS to the program using SDS. Sometimes the program SDS is linked to, may use a different set of allocators, but may want to allocate or free things that SDS will respectively free or allocate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested byte size of each allocated block or element. † |

**LMX result type:** `@`.

```c
void * sds_malloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`sds_malloc`](../db.lm2#L20117):**

```lm2
db\redis\hiredis\sds_malloc(input_size)
```

<details>
<summary>Details from the library documentation</summary>

Wrappers to the allocators used by SDS. Note that SDS will actually
just use the macros defined into sdsalloc.h in order to avoid to pay
the overhead of function calls. Here we define these wrappers only for
the programs SDS is linked to, if they want to touch the SDS internals
even if they use a different allocator.

</details>

**C implementation:** [sds.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1114)

Source: [sds.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1109) · [sds.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-272) · [LMX adapter: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20104) · [sds.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-276) · [LMX adapter: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20104) · [sds.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1109) · [sds.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-272) · [LMX adapter: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20104)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:276 (hiredis: sds_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-276) · [LMX adapter: db.lm2:20104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20104)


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

**Call shape [`sds_realloc`](../db.lm2#L17793):**

```lm2
db\redis\hiredis\sds_realloc(input_ptr input_size)
```

**C implementation:** [sds.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1115)

Source: [sds.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-277) · [LMX adapter: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17780)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:277 (hiredis: sds_realloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-277) · [LMX adapter: db.lm2:17780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17780)


<a id="method-capi_a07f1f7b78e3037c"></a>
## `sdsalloc`

sdsalloc() = sdsavail() + sdslen()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
static inline size_t sdsalloc ( const sds s )
```

**Native result:** `size_t`.

**Call shape [`sdsalloc`](../db.lm2#L16995):**

```lm2
db\redis\hiredis\sdsalloc(input_s)
```

**Implementation in header:** [sds.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)

Source: [sds.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-189) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989) · [sds.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:190 (hiredis: sdsalloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-190) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)


<a id="method-capi_6f092252bab7e64b"></a>
## `sdsavail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
static inline size_t sdsavail ( const sds s )
```

**Native result:** `size_t`.

**Call shape [`sdsavail`](../db.lm2#L17000):**

```lm2
db\redis\hiredis\sdsavail(input_s)
```

**Implementation in header:** [sds.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)

Source: [sds.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:114 (hiredis: sdsavail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-114) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)


<a id="method-capi_c663a12f3c6c3465"></a>
## `sdscat`

Append the specified null termianted C string to the sds string 's'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const: @char` | Source text/bytes used to initialize, append to or replace the SDS contents. † |

**LMX result type:** `sds`.

```c
sds sdscat ( sds s , const char * t )
```

**Native result:** `sds`.

**Call shape [`sdscat`](../db.lm2#L18715):**

```lm2
db\redis\hiredis\sdscat(input_s input_t)
```

<details>
<summary>Details from the library documentation</summary>

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

</details>

**C implementation:** [sds.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-396)

Source: [sds.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-392) · [sds.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-235) · [LMX adapter: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18707) · [sds.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-392)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:235 (hiredis: sdscat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-235) · [LMX adapter: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18707)


<a id="method-capi_ea1817eabf280a90"></a>
## `sdscatfmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `sds`.

```c
sds sdscatfmt ( sds s , char const * fmt , ... )
```

**Native result:** `sds`.

**Call form `sdscatfmt`:** variadic arguments require a finite typed specialization

**C implementation:** [sds.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-584)

Source: [sds.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-248) · [LMX description: databases_hiredis.lmx:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:248 (hiredis: sdscatfmt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-248) · [LMX description: databases_hiredis.lmx:518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-518)


<a id="method-capi_770021b9490020c8"></a>
## `sdscatlen`

Append the specified binary-safe string pointed by 't' of 'len' bytes to the end of the specified sds string 's'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const: @` | Source text/bytes used to initialize, append to or replace the SDS contents. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdscatlen ( sds s , const void * t , size_t len )
```

**Native result:** `sds`.

**Call shape [`sdscatlen`](../db.lm2#L18816):**

```lm2
db\redis\hiredis\sdscatlen(input_s input_t input_len)
```

<details>
<summary>Details from the library documentation</summary>

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

</details>

**C implementation:** [sds.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-381)

Source: [sds.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-376) · [sds.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-234) · [LMX adapter: db.lm2:18805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18805) · [sds.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-376)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:234 (hiredis: sdscatlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-234) · [LMX adapter: db.lm2:18805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18805)


<a id="method-capi_22804c7b2d8d47ab"></a>
## `sdscatprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `sds`.

```c
sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `sds`.

**Call form `sdscatprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [sds.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-559)

Source: [sds.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-242) · [LMX description: databases_hiredis.lmx:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-520)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:242 (hiredis: sdscatprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-242) · [LMX description: databases_hiredis.lmx:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_hiredis.lmx&lang=en#line-520)


<a id="method-capi_15a8ebc275173bed"></a>
## `sdscatrepr`

Append to the sds string "s" an escaped string representation where all the non-printable characters (tested with isprint()) are turned into escapes in the form "\n\r\a...." or "\x<hex-number>".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `p` | `const: @char` | Source bytes to append using an escaped printable representation. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdscatrepr ( sds s , const char * p , size_t len )
```

**Native result:** `sds`.

**Call shape [`sdscatrepr`](../db.lm2#L18757):**

```lm2
db\redis\hiredis\sdscatrepr(input_s input_p input_len)
```

<details>
<summary>Details from the library documentation</summary>

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

</details>

**C implementation:** [sds.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-875)

Source: [sds.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-869) · [sds.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-259) · [LMX adapter: db.lm2:18746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18746) · [sds.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-869)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:259 (hiredis: sdscatrepr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-259) · [LMX adapter: db.lm2:18746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18746)


<a id="method-capi_1219456f18aa2970"></a>
## `sdscatsds`

Append the specified sds 't' to the existing sds 's'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const: sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `sds`.

```c
sds sdscatsds ( sds s , const sds t )
```

**Native result:** `sds`.

**Call shape [`sdscatsds`](../db.lm2#L18800):**

```lm2
db\redis\hiredis\sdscatsds(input_s input_t)
```

<details>
<summary>Details from the library documentation</summary>

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

</details>

**C implementation:** [sds.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-404)

Source: [sds.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-400) · [sds.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-236) · [LMX adapter: db.lm2:18792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18792)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:236 (hiredis: sdscatsds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-236) · [LMX adapter: db.lm2:18792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18792)


<a id="method-capi_36effcd5d7e6769b"></a>
## `sdscatvprintf`

Like sdscatprintf() but gets va_list instead of being variadic.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `sds`.

```c
sds sdscatvprintf ( sds s , const char * fmt , va_list ap )
```

**Native result:** `sds`.

**Call shape [`sdscatvprintf`](../db.lm2#L18787):**

```lm2
db\redis\hiredis\sdscatvprintf(input_s input_fmt input_ap)
```

**C implementation:** [sds.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-506)

Source: [sds.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-505) · [sds.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-240) · [LMX adapter: db.lm2:18777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18777)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:240 (hiredis: sdscatvprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-240) · [LMX adapter: db.lm2:18777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18777)


<a id="method-capi_904e39db26b10c4f"></a>
## `sdsclear`

Modify an sds string in-place to make it empty (zero length). However all the existing buffer is not discarded but set as free space so that next append operations will not require allocations up to the number of bytes previously available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdsclear ( sds s )
```

**Native result:** `void`.

**Call shape [`sdsclear`](../db.lm2#L20063):**

```lm2
db\redis\hiredis\sdsclear(input_s)
```

**C implementation:** [sds.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-186)

Source: [sds.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-182) · [sds.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-252) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:252 (hiredis: sdsclear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-252) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)


<a id="method-capi_eb5f7451e448fa2e"></a>
## `sdscmp`

Compare two sds strings s1 and s2 with memcmp().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: sds` | Redis dynamic string containing character data and a stored length. † |
| `s2` | `const: sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `int`.

```c
int sdscmp ( const sds s1 , const sds s2 )
```

**Result:** positive if s1 > s2.
negative if s1 < s2.
0 if s1 and s2 are exactly the same binary string.

If two strings share exactly the same prefix, but one of the two has
additional characters, the longer string is considered to be greater than
the smaller one.

**Call shape [`sdscmp`](../db.lm2#L16975):**

```lm2
db\redis\hiredis\sdscmp(input_s1 input_s2)
```

**C implementation:** [sds.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-784)

Source: [sds.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-773) · [sds.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-253) · [LMX adapter: db.lm2:16964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16964)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:253 (hiredis: sdscmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-253) · [LMX adapter: db.lm2:16964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16964)


<a id="method-capi_b4ce178c3dd22948"></a>
## `sdscpy`

Like sdscpylen() but 't' must be a null-terminated string so that the length of the string is obtained with strlen().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const: @char` | Source text/bytes used to initialize, append to or replace the SDS contents. † |

**LMX result type:** `sds`.

```c
sds sdscpy ( sds s , const char * t )
```

**Native result:** `sds`.

**Call shape [`sdscpy`](../db.lm2#L18723):**

```lm2
db\redis\hiredis\sdscpy(input_s input_t)
```

**C implementation:** [sds.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-423)

Source: [sds.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-421) · [sds.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-238) · [LMX adapter: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18707) · [sds.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:238 (hiredis: sdscpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-238) · [LMX adapter: db.lm2:18707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18707)


<a id="method-capi_208fff52ff97d2c0"></a>
## `sdscpylen`

Destructively modify the sds string 's' to hold the specified binary safe string pointed by 't' of length 'len' bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `t` | `const: @char` | Source text/bytes used to initialize, append to or replace the SDS contents. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdscpylen ( sds s , const char * t , size_t len )
```

**Native result:** `sds`.

**Call shape [`sdscpylen`](../db.lm2#L18772):**

```lm2
db\redis\hiredis\sdscpylen(input_s input_t input_len)
```

**C implementation:** [sds.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-410)

Source: [sds.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-408) · [sds.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-237) · [LMX adapter: db.lm2:18761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18761) · [sds.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:237 (hiredis: sdscpylen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-237) · [LMX adapter: db.lm2:18761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18761)


<a id="method-capi_2573fd0ba47db05c"></a>
## `sdsdup`

Duplicate an sds string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `sds`.

```c
sds sdsdup ( const sds s )
```

**Native result:** `sds`.

**Call shape [`sdsdup`](../db.lm2#L16985):**

```lm2
db\redis\hiredis\sdsdup(input_s)
```

**C implementation:** [sds.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-153)

Source: [sds.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-152) · [sds.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-231) · [LMX adapter: db.lm2:16979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16979)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:231 (hiredis: sdsdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-231) · [LMX adapter: db.lm2:16979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16979)


<a id="method-capi_71b9a254666d4ec2"></a>
## `sdsempty`

Create an empty (zero length) sds string. Even in this case the string always has an implicit null term.

### Arguments

No arguments.

**LMX result type:** `sds`.

```c
sds sdsempty ( void )
```

**Native result:** `sds`.

**Call shape [`sdsempty`](../db.lm2#L19145):**

```lm2
db\redis\hiredis\sdsempty()
```

**C implementation:** [sds.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-142)

Source: [sds.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-140) · [sds.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-230) · [LMX adapter: db.lm2:19139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:230 (hiredis: sdsempty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-230) · [LMX adapter: db.lm2:19139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19139)


<a id="method-capi_571e7a3d75625160"></a>
## `sdsfree`

Free an sds string. No operation is performed if 's' is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdsfree ( sds s )
```

**Native result:** `void`.

**Call shape [`sdsfree`](../db.lm2#L20069):**

```lm2
db\redis\hiredis\sdsfree(input_s)
```

**C implementation:** [sds.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-158)

Source: [sds.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-157) · [sds.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-232) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:232 (hiredis: sdsfree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-232) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)


<a id="method-capi_6070977ddb5dcee7"></a>
## `sdsfreesplitres`

Free the result returned by sdssplitlen(), or do nothing if 'tokens' is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tokens` | `@sds` | Redis dynamic string containing character data and a stored length. † |
| `count` | `int` | Number of strings in the split result, read for freeing or returned by splitting. † |

```c
void sdsfreesplitres ( sds * tokens , int count )
```

**Native result:** `void`.

**Call shape [`sdsfreesplitres`](../db.lm2#L18615):**

```lm2
db\redis\hiredis\sdsfreesplitres(input_tokens input_count)
```

**C implementation:** [sds.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-862)

Source: [sds.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-861) · [sds.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-255) · [LMX adapter: db.lm2:18608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18608) · [sds.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:255 (hiredis: sdsfreesplitres)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-255) · [LMX adapter: db.lm2:18608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18608)


<a id="method-capi_7bc95fdc5e030697"></a>
## `sdsfromlonglong`

Create an sds string from a long long value. It is much faster than:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `longlong` | Signed integer value to render as decimal text. † |

**LMX result type:** `sds`.

```c
sds sdsfromlonglong ( long long value )
```

**Native result:** `sds`.

**Call shape [`sdsfromlonglong`](../db.lm2#L17238):**

```lm2
db\redis\hiredis\sdsfromlonglong(input_value)
```

<details>
<summary>Details from the library documentation</summary>

sdscatprintf(sdsempty(),"%lld\n", value);

</details>

**C implementation:** [sds.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-498)

Source: [sds.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-494) · [sds.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-258) · [LMX adapter: db.lm2:17232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17232) · [sds.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-494)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:258 (hiredis: sdsfromlonglong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-258) · [LMX adapter: db.lm2:17232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17232)


<a id="method-capi_e28f98ce51d45b5a"></a>
## `sdsgrowzero`

Grow the sds to have the specified length. Bytes that were not part of the original length of the sds will be set to zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `len` | `size_t` | Byte length of the source text or requested resulting string size. † |

**LMX result type:** `sds`.

```c
sds sdsgrowzero ( sds s , size_t len )
```

**Native result:** `sds`.

**Call shape [`sdsgrowzero`](../db.lm2#L18883):**

```lm2
db\redis\hiredis\sdsgrowzero(input_s input_len)
```

<details>
<summary>Details from the library documentation</summary>

if the specified length is smaller than the current length, no operation
is performed.

</details>

**C implementation:** [sds.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-363)

Source: [sds.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-358) · [sds.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-233) · [LMX adapter: db.lm2:18874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18874) · [sds.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-358)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:233 (hiredis: sdsgrowzero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-233) · [LMX adapter: db.lm2:18874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18874)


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

**Call shape [`sdsinclen`](../db.lm2#L18870):**

```lm2
db\redis\hiredis\sdsinclen(input_s input_inc)
```

**Implementation in header:** [sds.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164) · [LMX adapter: db.lm2:18864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18864)

Source: [sds.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164) · [LMX adapter: db.lm2:18864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18864)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:164 (hiredis: sdsinclen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-164) · [LMX adapter: db.lm2:18864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18864)


<a id="method-capi_62cc635fee6ac47e"></a>
## `sdsjoin`

Join an array of C strings using the specified separator (also a C string). Returns the result as an sds string.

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

**Native result:** `sds`.

**Call shape [`sdsjoin`](../db.lm2#L18573):**

```lm2
db\redis\hiredis\sdsjoin(input_argv input_argc input_sep)
```

**C implementation:** [sds.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1086)

Source: [sds.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1084) · [sds.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-262) · [LMX adapter: db.lm2:18563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18563) · [sds.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1084)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:262 (hiredis: sdsjoin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-262) · [LMX adapter: db.lm2:18563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18563)


<a id="method-capi_1aeb3ac667375cb6"></a>
## `sdsjoinsds`

Like sdsjoin, but joins an array of SDS strings.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `@sds` | Redis dynamic string containing character data and a stored length. † |
| `argc` | `int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |
| `sep` | `const: @char` | Separator text inserted between strings or used to split the source text. † |
| `seplen` | `size_t` | Length or extent of the data referenced by `sep`. † |

**LMX result type:** `sds`.

```c
sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )
```

**Native result:** `sds`.

**Call shape [`sdsjoinsds`](../db.lm2#L18651):**

```lm2
db\redis\hiredis\sdsjoinsds(input_argv input_argc input_sep input_seplen)
```

**C implementation:** [sds.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1098)

Source: [sds.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1097) · [sds.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-263) · [LMX adapter: db.lm2:18639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18639) · [sds.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1097)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:263 (hiredis: sdsjoinsds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-263) · [LMX adapter: db.lm2:18639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18639)


<a id="method-capi_7c33f7f035161c35"></a>
## `sdslen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: sds` | Redis dynamic string containing character data and a stored length. † |

**LMX result type:** `size_t`.

```c
static inline size_t sdslen ( const sds s )
```

**Native result:** `size_t`.

**Call shape [`sdslen`](../db.lm2#L17005):**

```lm2
db\redis\hiredis\sdslen(input_s)
```

**Implementation in header:** [sds.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)

Source: [sds.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:97 (hiredis: sdslen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-97) · [LMX adapter: db.lm2:16989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16989)


<a id="method-capi_cb6a6d6763f47f98"></a>
## `sdsmapchars`

Modify the string substituting all the occurrences of the set of characters specified in the 'from' string to the corresponding character in the 'to' array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `from` | `const: @char` | Parallel source/replacement character table for in-place character mapping. † |
| `to` | `const: @char` | Parallel source/replacement character table for in-place character mapping. † |
| `setlen` | `size_t` | Number of character mappings in the parallel from/to tables. † |

**LMX result type:** `sds`.

```c
sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )
```

**Native result:** `sds`.

**Call shape [`sdsmapchars`](../db.lm2#L18741):**

```lm2
db\redis\hiredis\sdsmapchars(input_s input_from input_to input_setlen)
```

<details>
<summary>Details from the library documentation</summary>

For instance: sdsmapchars(mystring, "ho", "01", 2)
will have the effect of turning the string "hello" into "0ell1".

The function returns the sds string pointer, that is always the same
as the input pointer since no resize is needed.

</details>

**C implementation:** [sds.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1070)

Source: [sds.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1061) · [sds.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-261) · [LMX adapter: db.lm2:18728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18728) · [sds.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-1061)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:261 (hiredis: sdsmapchars)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-261) · [LMX adapter: db.lm2:18728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18728)


<a id="method-capi_de12b44eb4bf15d6"></a>
## `sdsnew`

Create a new sds string starting from a null terminated C string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `init` | `const: @char` | Source text/bytes used to initialize, append to or replace the SDS contents. † |

**LMX result type:** `sds`.

```c
sds sdsnew ( const char * init )
```

**Native result:** `sds`.

**Call shape [`sdsnew`](../db.lm2#L16927):**

```lm2
db\redis\hiredis\sdsnew(input_init)
```

**C implementation:** [sds.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-147)

Source: [sds.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-146) · [sds.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-229) · [LMX adapter: db.lm2:16921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16921) · [sds.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:229 (hiredis: sdsnew)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-229) · [LMX adapter: db.lm2:16921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16921)


<a id="method-capi_de7fa1cce642e54b"></a>
## `sdsnewlen`

Create a new sds string with the content specified by the 'init' pointer and 'initlen'. If NULL is used for 'init' the string is initialized with zero bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `init` | `const: @` | Source text/bytes used to initialize, append to or replace the SDS contents. † |
| `initlen` | `size_t` | Length or extent of the data referenced by `init`. † |

**LMX result type:** `sds`.

```c
sds sdsnewlen ( const void * init , size_t initlen )
```

**Native result:** `sds`.

**Call shape [`sdsnewlen`](../db.lm2#L17649):**

```lm2
db\redis\hiredis\sdsnewlen(input_init input_initlen)
```

<details>
<summary>Details from the library documentation</summary>

The string is always null-terminated (all the sds strings are, always) so
even if you create an sds string with:

mystring = sdsnewlen("abc",3);

You can print the string with printf() as there is an implicit \0 at the
end of the string. However the string is binary safe and can contain
\0 characters in the middle, as the length is stored in the sds header.

</details>

**C implementation:** [sds.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-83)

Source: [sds.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-71) · [sds.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-228) · [LMX adapter: db.lm2:17640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17640) · [sds.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:228 (hiredis: sdsnewlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-228) · [LMX adapter: db.lm2:17640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17640)


<a id="method-capi_89268329fd5df91a"></a>
## `sdsrange`

Turn the string into a smaller (or equal) string containing only the substring specified by the 'start' and 'end' indexes.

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

**Result:** -1 (error) if sdslen(s) is larger than maximum positive ssize_t value.
0 on success.

Example:

s = sdsnew("Hello World");
sdsrange(s,1,-1); => "ello World"

**Call shape [`sdsrange`](../db.lm2#L18847):**

```lm2
db\redis\hiredis\sdsrange(input_s input_start input_end)
```

<details>
<summary>Details from the library documentation</summary>

start and end can be negative, where -1 means the last character of the
string, -2 the penultimate character, and so forth.

The interval is inclusive, so the start and end characters will be part
of the resulting string.

The string is modified in-place.

</details>

**C implementation:** [sds.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-729)

Source: [sds.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-709) · [sds.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-250) · [LMX adapter: db.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18834) · [sds.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:250 (hiredis: sdsrange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-250) · [LMX adapter: db.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18834)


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

**Call shape [`sdssetalloc`](../db.lm2#L18893):**

```lm2
db\redis\hiredis\sdssetalloc(input_s input_newlen)
```

**Implementation in header:** [sds.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207) · [LMX adapter: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

Source: [sds.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207) · [LMX adapter: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:207 (hiredis: sdssetalloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-207) · [LMX adapter: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)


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

**Call shape [`sdssetlen`](../db.lm2#L18899):**

```lm2
db\redis\hiredis\sdssetlen(input_s input_newlen)
```

**Implementation in header:** [sds.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140) · [LMX adapter: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

Source: [sds.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140) · [LMX adapter: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:140 (hiredis: sdssetlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-140) · [LMX adapter: db.lm2:18887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18887)


<a id="method-capi_9ecdf24d0dd115d4"></a>
## `sdssplitargs`

Split a line into arguments, where every argument can be in the following programming-language REPL-alike form:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `line` | `const: @char` | Command-like text to tokenize into an argument vector, honoring quotes and escapes. † |
| `argc` | `@int` | Number of strings to join or argument slots produced by splitting, according to this operation. † |

**LMX result type:** `@sds`.

```c
sds * sdssplitargs ( const char * line , int * argc )
```

**Native result:** `sds *`.

**Call shape [`sdssplitargs`](../db.lm2#L17622):**

```lm2
db\redis\hiredis\sdssplitargs(input_line input_argc)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [sds.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-943)

Source: [sds.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-924) · [sds.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-260) · [LMX adapter: db.lm2:17614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17614) · [sds.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-924)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:260 (hiredis: sdssplitargs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-260) · [LMX adapter: db.lm2:17614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17614)


<a id="method-capi_0b17891cf6ecd908"></a>
## `sdssplitlen`

Split 's' with separator in 'sep'. An array of sds strings is returned. *count will be set by reference to the number of tokens returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Source text to split into substrings. † |
| `len` | `int` | Byte length of the source text or requested resulting string size. † |
| `sep` | `const: @char` | Separator text inserted between strings or used to split the source text. † |
| `seplen` | `int` | Length or extent of the data referenced by `sep`. † |
| `count` | `@int` | Number of strings in the split result, read for freeing or returned by splitting. † |

**LMX result type:** `@sds`.

```c
sds * sdssplitlen ( const char * s , int len , const char * sep , int seplen , int * count )
```

**Native result:** `sds *`.

**Call shape [`sdssplitlen`](../db.lm2#L17594):**

```lm2
db\redis\hiredis\sdssplitlen(input_s input_len input_sep input_seplen input_count)
```

<details>
<summary>Details from the library documentation</summary>

On out of memory, zero length string, zero length
separator, NULL is returned.

Note that 'sep' is able to split a string using
a multi-character separator. For example
sdssplit("foo_-_bar","_-_"); will return two
elements "foo" and "bar".

This version of the function is binary-safe but
requires length arguments. sdssplit() is just the
same function but for zero-terminated strings.

</details>

**C implementation:** [sds.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-812)

Source: [sds.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-796) · [sds.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-254) · [LMX adapter: db.lm2:17579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17579) · [sds.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-796)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:254 (hiredis: sdssplitlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-254) · [LMX adapter: db.lm2:17579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17579)


<a id="method-capi_dcd2fb8040cfc31d"></a>
## `sdstolower`

Apply tolower() to every character of the sds string 's'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdstolower ( sds s )
```

**Native result:** `void`.

**Call shape [`sdstolower`](../db.lm2#L20075):**

```lm2
db\redis\hiredis\sdstolower(input_s)
```

**C implementation:** [sds.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-760)

Source: [sds.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-759) · [sds.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-256) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:256 (hiredis: sdstolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-256) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)


<a id="method-capi_6c891d56da70276e"></a>
## `sdstoupper`

Apply toupper() to every character of the sds string 's'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdstoupper ( sds s )
```

**Native result:** `void`.

**Call shape [`sdstoupper`](../db.lm2#L20081):**

```lm2
db\redis\hiredis\sdstoupper(input_s)
```

**C implementation:** [sds.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-767)

Source: [sds.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-766) · [sds.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-257) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:257 (hiredis: sdstoupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-257) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)


<a id="method-capi_0b44087a60a6b5ad"></a>
## `sdstrim`

Remove the part of the string from left and from right composed just of contiguous characters found in 'cset', that is a null terminted C string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |
| `cset` | `const: @char` | Set of characters to remove from both ends of the string. † |

**LMX result type:** `sds`.

```c
sds sdstrim ( sds s , const char * cset )
```

**Native result:** `sds`.

**Call shape [`sdstrim`](../db.lm2#L18703):**

```lm2
db\redis\hiredis\sdstrim(input_s input_cset)
```

<details>
<summary>Details from the library documentation</summary>

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

Example:

s = sdsnew("AA...AA.a.aa.aHelloWorld     :::");
s = sdstrim(s,"Aa. :");
printf("%s\n", s);

Output will be just "Hello World".

</details>

**C implementation:** [sds.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-694)

Source: [sds.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-680) · [sds.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-249) · [LMX adapter: db.lm2:18694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18694) · [sds.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-680)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:249 (hiredis: sdstrim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-249) · [LMX adapter: db.lm2:18694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18694)


<a id="method-capi_945373c122e9a167"></a>
## `sdsupdatelen`

Set the sds string length to the length as obtained with strlen(), so considering as content only up to the first null term character.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `sds` | Redis dynamic string containing character data and a stored length. † |

```c
void sdsupdatelen ( sds s )
```

**Native result:** `void`.

**Call shape [`sdsupdatelen`](../db.lm2#L20088):**

```lm2
db\redis\hiredis\sdsupdatelen(input_s)
```

<details>
<summary>Details from the library documentation</summary>

This function is useful when the sds string is hacked manually in some
way, like in the following example:

s = sdsnew("foobar");
s[2] = '\0';
sdsupdatelen(s);
printf("%d\n", sdslen(s));

The output will be "2", but if we comment out the call to sdsupdatelen()
the output will be "6" as the string was modified but the logical length
remains 6 bytes.

</details>

**C implementation:** [sds.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-177)

Source: [sds.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.c&lang=en#line-163) · [sds.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-251) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [C source: sds.h:251 (hiredis: sdsupdatelen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsds.h&lang=en#line-251) · [LMX adapter: db.lm2:20056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-20056)


<a id="method-capi_d8ac9ee770ed0bec"></a>
## `win32_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `addr` | `const: @struct_sockaddr` | Local socket address to bind. † |
| `addrlen` | `socklen_t` | Length or extent of the data referenced by `addr`. † |

**LMX result type:** `int`.

```c
int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Call shape [`win32_bind`](../db.lm2#L17353):**

```lm2
db\redis\hiredis\win32_bind(input_sockfd input_addr input_addrlen)
```

**C implementation:** [sockcompat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-171)

Source: [sockcompat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-65) · [LMX adapter: db.lm2:17344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17344)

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

**Call shape [`win32_close`](../db.lm2#L16906):**

```lm2
db\redis\hiredis\win32_close(input_fd)
```

**C implementation:** [sockcompat.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-240)

Source: [sockcompat.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-69) · [LMX adapter: db.lm2:16901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16901)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_0e6b308cc80313b5"></a>
## `win32_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `addr` | `const: @struct_sockaddr` | Remote socket address to connect to. † |
| `addrlen` | `socklen_t` | Length or extent of the data referenced by `addr`. † |

**LMX result type:** `int`.

```c
int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Call shape [`win32_connect`](../db.lm2#L17360):**

```lm2
db\redis\hiredis\win32_connect(input_sockfd input_addr input_addrlen)
```

**C implementation:** [sockcompat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-177)

Source: [sockcompat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-66) · [LMX adapter: db.lm2:17344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17344)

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

**Call shape [`win32_freeaddrinfo`](../db.lm2#L19965):**

```lm2
db\redis\hiredis\win32_freeaddrinfo(input_res)
```

**C implementation:** [sockcompat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-149)

Source: [sockcompat.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-62) · [LMX adapter: db.lm2:19961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-19961)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_6a67ff95e916f58c"></a>
## `win32_gai_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errcode` | `int` | Address-resolution error code whose message is requested. † |

**LMX result type:** `const: @char`.

```c
const char * win32_gai_strerror ( int errcode )
```

**Native result:** `const char *`.

**Call shape [`win32_gai_strerror`](../db.lm2#L17227):**

```lm2
db\redis\hiredis\win32_gai_strerror(input_errcode)
```

**C implementation:** [sockcompat.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-134)

Source: [sockcompat.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-61) · [LMX adapter: db.lm2:17222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17222)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_5101ecdadc8fa69f"></a>
## `win32_getaddrinfo`

Emulate the parts of the BSD socket API that we need (override the winsock signatures).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `const: @char` | Host name or textual address to resolve. † |
| `service` | `const: @char` | Service name or numeric port text to combine with the resolved address. † |
| `hints` | `const: @struct_addrinfo` | Constraints on returned addresses: family, socket type, protocol and lookup flags. † |
| `res` | `@@struct_addrinfo` | Receives the linked list of matching socket addresses and protocol information. † |

**LMX result type:** `int`.

```c
int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )
```

**Native result:** `int`.

**Call shape [`win32_getaddrinfo`](../db.lm2#L17413):**

```lm2
db\redis\hiredis\win32_getaddrinfo(input_node input_service input_hints input_res)
```

**C implementation:** [sockcompat.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-115)

Source: [sockcompat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-59) · [LMX adapter: db.lm2:17400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17400) · [sockcompat.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-60) · [LMX adapter: db.lm2:17400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17400) · [sockcompat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-59) · [LMX adapter: db.lm2:17400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17400)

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

**Call shape [`win32_getsockopt`](../db.lm2#L17321):**

```lm2
db\redis\hiredis\win32_getsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

**C implementation:** [sockcompat.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-198)

Source: [sockcompat.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-67) · [LMX adapter: db.lm2:17308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17308)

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

**Call shape [`win32_ioctl`](../db.lm2#L17374):**

```lm2
db\redis\hiredis\win32_ioctl(input_fd input_request input_argp)
```

**C implementation:** [sockcompat.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-165)

Source: [sockcompat.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-64) · [LMX adapter: db.lm2:17365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17365)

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

**Call shape [`win32_poll`](../db.lm2#L18665):**

```lm2
db\redis\hiredis\win32_poll(input_fds input_nfds input_timeout)
```

**C implementation:** [sockcompat.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-258)

Source: [sockcompat.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-73) · [LMX adapter: db.lm2:18656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-18656)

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

**Call shape [`win32_recv`](../db.lm2#L17339):**

```lm2
db\redis\hiredis\win32_recv(input_sockfd input_buf input_len input_flags)
```

**C implementation:** [sockcompat.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-246)

Source: [sockcompat.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-70) · [LMX adapter: db.lm2:17326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17326)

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

**Call shape [`win32_redisKeepAlive`](../db.lm2#L17285):**

```lm2
db\redis\hiredis\win32_redisKeepAlive(input_sockfd input_interval_ms)
```

**C implementation:** [sockcompat.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-264)

Source: [sockcompat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-75) · [LMX adapter: db.lm2:17277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17277)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_3494eb43032b7283"></a>
## `win32_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `buf` | `const: @` | Source bytes to transmit through the socket; vector forms contain the source segments. † |
| `len` | `size_t` | Number of source bytes to transmit. † |
| `flags` | `int` | Socket message flags controlling this receive/send operation, such as peeking or nonblocking handling where supported. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`win32_send`](../db.lm2#L17272):**

```lm2
db\redis\hiredis\win32_send(input_sockfd input_buf input_len input_flags)
```

**C implementation:** [sockcompat.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-252)

Source: [sockcompat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-71) · [LMX adapter: db.lm2:17260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17260)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)


<a id="method-capi_397aa8afc2818807"></a>
## `win32_setsockopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Socket descriptor on which the network operation is performed. † |
| `level` | `int` | Protocol layer at which the socket option is interpreted. † |
| `optname` | `int` | Identifier of the socket option being queried or configured. † |
| `optval` | `const: @` | New value for the selected socket option. † |
| `optlen` | `socklen_t` | Size of the supplied socket-option value in bytes. † |

**LMX result type:** `int`.

```c
int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )
```

**Native result:** `int`.

**Call shape [`win32_setsockopt`](../db.lm2#L17303):**

```lm2
db\redis\hiredis\win32_setsockopt(input_sockfd input_level input_optname input_optval input_optlen)
```

**C implementation:** [sockcompat.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-227)

Source: [sockcompat.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-68) · [LMX adapter: db.lm2:17290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17290)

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

**Call shape [`win32_socket`](../db.lm2#L17218):**

```lm2
db\redis\hiredis\win32_socket(input_domain input_type input_protocol)
```

**C implementation:** [sockcompat.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.c&lang=en#line-153)

Source: [sockcompat.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhiredis%2Fsockcompat.h&lang=en#line-63) · [LMX adapter: db.lm2:17209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-17209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Redis](https://en.wikipedia.org/wiki/Redis) · [Repository: hiredis](https://github.com/redis/hiredis)
