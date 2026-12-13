# acoustic:jansson — method reference

Pinned source version: `2.15.1`. License: MIT AND LicenseRef-Lucent-dtoa-permissive AND LicenseRef-lookup3-Public-Domain.

<a id="example"></a>
## LMX example · `jansson_version_cmp`

The application needs Jansson 2.15.1 or later. Compare the loaded version with that minimum.

```lm2
HasRequiredJansson:
    return: int
    run:
        int:
            major := 2
            minor := 15
            patch := 1
            order := document\json\jansson\jansson_version_cmp(major minor patch)
        return: order >= 0
```

Zero means an exact match. A newer version gives a positive result. Either satisfies the requirement.

[`jansson_version_cmp`](#method-capi_49f65f3906c14e7d)

## Practical examples

- [Modify an independent JSON copy](#scenario-data_jansson_deep_copy)
- [Reject duplicate keys and decode Unicode](#scenario-data_jansson_strict_decode)

## Function examples

[`json_array_size`](#worked-capi_304891d655ed20f0) · [`json_object_seed`](#worked-capi_907532dff4e6022c) · [`json_object_size`](#worked-capi_7a1ab211076e92c9)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_49f65f3906c14e7d"></a>
## `jansson_version_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `major` | `int` | Major component of the version compared with the linked Jansson library. † |
| `minor` | `int` | Minor component of the version compared with the linked Jansson library. † |
| `micro` | `int` | Patch component of the version compared with the linked Jansson library. † |

**LMX result type:** `int`.

```c
int jansson_version_cmp ( int major , int minor , int micro )
```

**Native result:** `int`.

**LMX example:**

```lm2
document\json\jansson\jansson_version_cmp(2 15 1)
```

Expected result — `0`.

**Call shape [`jansson_version_cmp`](../document.lm2#L65496):**

```lm2
document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
```

**C implementation:** [version.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-16)

Source: [jansson.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-419) · [LMX adapter: document.lm2:65489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65489)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:419 (jansson: jansson_version_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-419) · [LMX adapter: document.lm2:65489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65489)


<a id="method-capi_6219d15ac036be8f"></a>
## `jansson_version_str`

runtime version checking

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * jansson_version_str ( void )
```

**Native result:** `const char *`.

**Call shape [`jansson_version_str`](../document.lm2#L66201):**

```lm2
document\json\jansson\jansson_version_str()
```

**C implementation:** [version.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-14)

Source: [jansson.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-416) · [LMX adapter: document.lm2:66195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66195) · [jansson.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-418) · [LMX adapter: document.lm2:66195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:418 (jansson: jansson_version_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-418) · [LMX adapter: document.lm2:66195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66195)


<a id="method-capi_93fa6a62ecd0e15c"></a>
## `json_array`

array **

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_array ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_array`](../document.lm2#L66210):**

```lm2
document\json\jansson\array()
```

**C implementation:** [value.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-433)

Source: [value.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-431) · [jansson.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-96) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:96 (jansson: json_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-96) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)


<a id="method-capi_869cd83e6124370b"></a>
## `json_array_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_array_append ( json_t * array , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_array_append`](../document.lm2#L66385):**

```lm2
document\json\jansson\array_append(input_array input_value)
```

**Implementation in header:** [jansson.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379)

Source: [jansson.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:303 (jansson: json_array_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379)


<a id="method-capi_dcde2798940ca59e"></a>
## `json_array_append_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_array_append_new ( json_t * array , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_array_append_new`](../document.lm2#L66391):**

```lm2
document\json\jansson\array_append_new(input_array input_value)
```

**C implementation:** [value.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-533)

Source: [jansson.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-293) · [LMX adapter: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:293 (jansson: json_array_append_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-293) · [LMX adapter: document.lm2:66379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66379)


<a id="method-capi_aaee72289201d4b0"></a>
## `json_array_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_array_clear ( json_t * array )
```

**Native result:** `int`.

**Call shape [`json_array_clear`](../document.lm2#L66375):**

```lm2
document\json\jansson\array_clear(input_array)
```

**C implementation:** [value.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-607)

Source: [jansson.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-296) · [LMX adapter: document.lm2:66370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66370)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:296 (jansson: json_array_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-296) · [LMX adapter: document.lm2:66370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66370)


<a id="method-capi_3929a38ea37369b5"></a>
## `json_array_extend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_array_extend ( json_t * array , json_t * other )
```

**Native result:** `int`.

**Call shape [`json_array_extend`](../document.lm2#L66366):**

```lm2
document\json\jansson\array_extend(input_array input_other)
```

**C implementation:** [value.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-622)

Source: [jansson.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-297) · [LMX adapter: document.lm2:66360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66360)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:297 (jansson: json_array_extend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-297) · [LMX adapter: document.lm2:66360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66360)


<a id="method-capi_0fdd7fd9f7c002e2"></a>
## `json_array_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `index` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |

**LMX result type:** `@json_t`.

```c
json_t * json_array_get ( const json_t * array , size_t index ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_array_get`](../document.lm2#L65861):**

```lm2
document\json\jansson\array_get(input_array input_index)
```

**C implementation:** [value.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-468)

Source: [jansson.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-290) · [LMX adapter: document.lm2:65854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65854)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:290 (jansson: json_array_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-290) · [LMX adapter: document.lm2:65854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65854)


<a id="method-capi_e746b9dd76031947"></a>
## `json_array_insert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `ind` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_array_insert ( json_t * array , size_t ind , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_array_insert`](../document.lm2#L66164):**

```lm2
document\json\jansson\array_insert(input_array input_ind input_value)
```

**Implementation in header:** [jansson.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66155)

Source: [jansson.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:307 (jansson: json_array_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66155)


<a id="method-capi_91fadc09aa8bb619"></a>
## `json_array_insert_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `index` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_array_insert_new ( json_t * array , size_t index , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_array_insert_new`](../document.lm2#L66184):**

```lm2
document\json\jansson\array_insert_new(input_array input_index input_value)
```

**C implementation:** [value.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-556)

Source: [jansson.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-294) · [LMX adapter: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66175)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:294 (jansson: json_array_insert_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-294) · [LMX adapter: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66175)


<a id="method-capi_d40ab37dd578ba11"></a>
## `json_array_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `index` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |

**LMX result type:** `int`.

```c
int json_array_remove ( json_t * array , size_t index )
```

**Native result:** `int`.

**Call shape [`json_array_remove`](../document.lm2#L66150):**

```lm2
document\json\jansson\array_remove(input_array input_index)
```

**C implementation:** [value.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-586)

Source: [jansson.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-295) · [LMX adapter: document.lm2:66143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66143)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:295 (jansson: json_array_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-295) · [LMX adapter: document.lm2:66143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66143)


<a id="method-capi_eb6cf46792a72f6e"></a>
## `json_array_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `ind` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_array_set ( json_t * array , size_t ind , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_array_set`](../document.lm2#L66171):**

```lm2
document\json\jansson\array_set(input_array input_ind input_value)
```

**Implementation in header:** [jansson.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66155)

Source: [jansson.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:299 (jansson: json_array_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:66155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66155)


<a id="method-capi_013046d98d4bfcf6"></a>
## `json_array_set_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `index` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_array_set_new ( json_t * array , size_t index , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_array_set_new`](../document.lm2#L66191):**

```lm2
document\json\jansson\array_set_new(input_array input_index input_value)
```

**C implementation:** [value.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-480)

Source: [jansson.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-292) · [LMX adapter: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66175)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:292 (jansson: json_array_set_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-292) · [LMX adapter: document.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66175)


<a id="method-capi_304891d655ed20f0"></a>
## `json_array_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `size_t`.

```c
size_t json_array_size ( const json_t * array )
```

**Native result:** `size_t`.

**Call shape [`json_array_size`](../document.lm2#L66280):**

```lm2
document\json\jansson\array_size(input_array)
```

<a id="worked-capi_304891d655ed20f0"></a>
**LMX example · `json_array_size`**

Compare the result of `array_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\json\jansson\array_size(array)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [value.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-461)

Source: [jansson.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-289) · [LMX adapter: document.lm2:66275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66275)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:289 (jansson: json_array_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-289) · [LMX adapter: document.lm2:66275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66275)


<a id="method-capi_7f90e103d223f411"></a>
## `json_copy`

copying

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `@json_t`.

```c
json_t * json_copy ( json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_copy`](../document.lm2#L66488):**

```lm2
document\json\jansson\copy(input_value)
```

<details>
<summary>Details from the library documentation</summary>

copying **

</details>

**C implementation:** [value.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1058)

Source: [value.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1056) · [jansson.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-351) · [LMX adapter: document.lm2:66482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66482) · [jansson.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-353) · [LMX adapter: document.lm2:66482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66482)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:353 (jansson: json_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-353) · [LMX adapter: document.lm2:66482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66482)


<a id="method-capi_708542bb97f5a051"></a>
## `json_decref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

```c
static JSON_INLINE void json_decref ( json_t * json )
```

**Native result:** `JSON_INLINE void`.

**Call shape [`json_decref`](../document.lm2#L66408):**

```lm2
document\json\jansson\decref(input_json)
```

**Implementation in header:** [jansson.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66404)

Source: [jansson.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66404)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:131 (jansson: json_decref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66404)


<a id="method-capi_3d295399b7bf484e"></a>
## `json_decrefp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

```c
static JSON_INLINE void json_decrefp ( json_t * * json )
```

**Native result:** `JSON_INLINE void`.

**Call shape [`json_decrefp`](../document.lm2#L66497):**

```lm2
document\json\jansson\decrefp(input_json)
```

**Implementation in header:** [jansson.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66493)

Source: [jansson.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66493)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:137 (jansson: json_decrefp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66493)


<a id="method-capi_8bffdc5ee66d3cd2"></a>
## `json_deep_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `@json_t`.

```c
json_t * json_deep_copy ( const json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_deep_copy`](../document.lm2#L66355):**

```lm2
document\json\jansson\deep_copy(input_value)
```

**C implementation:** [value.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1082)

Source: [jansson.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-354) · [LMX adapter: document.lm2:66350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66350)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:354 (jansson: json_deep_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-354) · [LMX adapter: document.lm2:66350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66350)

<a id="scenario-data_jansson_deep_copy"></a>
**Modify an independent JSON copy**

Deep-copy a document with nested settings. Editing the nested object in the copy must leave the original unchanged, unlike reusing the same tree.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JanssonDeepCopy:
    return: int
    run:
        []char:
            settingsJson := "{\"settings\":{\"retries\":3}}\0"
            settingsKey := "settings\0"
            retriesKey := "retries\0"
        @document\json\jansson\json_t: original := document\json\loads(@settingsJson[0], 0, 0)
        Standard\assert(original != 0)
        @document\json\jansson\json_t: copy := document\json\deep_copy(original)
        Standard\assert(copy != 0)
        @document\json\jansson\json_t: settings := document\json\object_get(copy, @settingsKey[0])
        Standard\assert(settings != 0)
        @document\json\jansson\json_t: replacement := document\json\integer(7)
        Standard\assert(replacement != 0)
        Standard\assert(document\json\object_set_new(settings, @retriesKey[0], replacement) = 0)
        Standard\assert(document\json\integer_value(document\json\object_get(document\json\object_get(original, @settingsKey[0]), @retriesKey[0])) = 3)
        Standard\assert(document\json\integer_value(document\json\object_get(settings, @retriesKey[0])) = 7)
        document\json\decref(copy)
        document\json\decref(original)
        Standard\puts("retries: original 3, copy 7")
        return: 0
```

The original retry count remains 3 and the copy contains 7. Release both documents separately; set_new transfers ownership of the new integer to its object.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.lm3&lang=en&ref=main#line-1)


<a id="method-capi_67f111ced3c6be18"></a>
## `json_delete`

do not call json_delete directly

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

```c
void json_delete ( json_t * json )
```

**Native result:** `void`.

**Call shape [`json_delete`](../document.lm2#L66414):**

```lm2
document\json\jansson\delete(input_json)
```

<details>
<summary>Details from the library documentation</summary>

deletion **

</details>

**C implementation:** [value.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-993)

Source: [value.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-991) · [jansson.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-128) · [LMX adapter: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66404) · [jansson.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-129) · [LMX adapter: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66404)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:129 (jansson: json_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-129) · [LMX adapter: document.lm2:66404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66404)


<a id="method-capi_af4b923613ae09d9"></a>
## `json_dump_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `callback` | `json_dump_callback_t` | Consumes successive chunks of serialized JSON text and reports write success or failure. † |
| `data` | `@` | Application state passed unchanged to the JSON read or write callback. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dump_callback ( const json_t * json , json_dump_callback_t callback , void * data , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dump_callback`](../document.lm2#L65820):**

```lm2
document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
```

**C implementation:** [dump.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-483)

Source: [jansson.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-399) · [LMX adapter: document.lm2:65808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65808)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:399 (jansson: json_dump_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-399) · [LMX adapter: document.lm2:65808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65808)


<a id="method-capi_ef98f85adcfbd30b"></a>
## `json_dump_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dump_file ( const json_t * json , const char * path , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dump_file`](../document.lm2#L65776):**

```lm2
document\json\jansson\dump_file(input_json input_path input_flags)
```

**C implementation:** [dump.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-468)

Source: [jansson.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-398) · [LMX adapter: document.lm2:65767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65767)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:398 (jansson: json_dump_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-398) · [LMX adapter: document.lm2:65767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65767)


<a id="method-capi_1a40d491e65c96a6"></a>
## `json_dumpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `buffer` | `@char` | Destination byte buffer for the serialized JSON text. † |
| `size` | `size_t` | Capacity of buffer in bytes; the function reports the required serialized size. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `size_t`.

```c
size_t json_dumpb ( const json_t * json , char * buffer , size_t size , size_t flags )
```

**Native result:** `size_t`.

**Call shape [`json_dumpb`](../document.lm2#L65849):**

```lm2
document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
```

**C implementation:** [dump.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-451)

Source: [jansson.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-395) · [LMX adapter: document.lm2:65839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65839)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:395 (jansson: json_dumpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-395) · [LMX adapter: document.lm2:65839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65839)


<a id="method-capi_1fde950fe44ebfe5"></a>
## `json_dumpf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `output` | `@FILE` | C file stream used by the operation. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dumpf ( const json_t * json , FILE * output , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dumpf`](../document.lm2#L65834):**

```lm2
document\json\jansson\dumpf(input_json input_output input_flags)
```

**C implementation:** [dump.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-460)

Source: [jansson.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-396) · [LMX adapter: document.lm2:65825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65825)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:396 (jansson: json_dumpf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-396) · [LMX adapter: document.lm2:65825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65825)


<a id="method-capi_6edc1ef179b468ac"></a>
## `json_dumpfd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `output` | `int` | Open file descriptor receiving the serialized JSON text. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dumpfd ( const json_t * json , int output , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dumpfd`](../document.lm2#L65803):**

```lm2
document\json\jansson\dumpfd(input_json input_output input_flags)
```

**C implementation:** [dump.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-464)

Source: [jansson.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-397) · [LMX adapter: document.lm2:65794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65794)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:397 (jansson: json_dumpfd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-397) · [LMX adapter: document.lm2:65794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65794)


<a id="method-capi_b9156ccd2ddf1730"></a>
## `json_dumps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `@char`.

```c
char * json_dumps ( const json_t * json , size_t flags ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `char *`.

**Call shape [`json_dumps`](../document.lm2#L65872):**

```lm2
document\json\jansson\dumps(input_json input_flags)
```

**C implementation:** [dump.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-428)

Source: [jansson.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-394) · [LMX adapter: document.lm2:65865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65865)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:394 (jansson: json_dumps)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-394) · [LMX adapter: document.lm2:65865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65865)


<a id="method-capi_c0c2021a34cf995c"></a>
## `json_equal`

equality

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value1` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value2` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_equal ( const json_t * value1 , const json_t * value2 )
```

**Native result:** `int`.

**Call shape [`json_equal`](../document.lm2#L66346):**

```lm2
document\json\jansson\equal(input_value1 input_value2)
```

<details>
<summary>Details from the library documentation</summary>

equality **

</details>

**C implementation:** [value.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1022)

Source: [value.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1020) · [jansson.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-347) · [LMX adapter: document.lm2:66339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66339) · [jansson.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-349) · [LMX adapter: document.lm2:66339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66339)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:349 (jansson: json_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-349) · [LMX adapter: document.lm2:66339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66339)


<a id="method-capi_3e7862ae784863ec"></a>
## `json_error_code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `const: @json_error_t` | Existing error record from which the encoded error code is extracted. † |

**LMX result type:** `enum_json_error_code`.

```c
static JSON_INLINE enum json_error_code json_error_code ( const json_error_t * e )
```

**Native result:** `JSON_INLINE enum json_error_code`.

**Call shape [`json_error_code`](../document.lm2#L66270):**

```lm2
document\json\jansson\error_code(input_e)
```

**Implementation in header:** [jansson.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:66265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66265)

Source: [jansson.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:66265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66265)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:181 (jansson: json_error_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:66265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66265)


<a id="method-capi_e8a81c1c0eb2c33b"></a>
## `json_false`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_false ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_false`](../document.lm2#L66215):**

```lm2
document\json\jansson\false()
```

**C implementation:** [value.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-981)

Source: [jansson.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-104) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:104 (jansson: json_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-104) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)


<a id="method-capi_50943e125e697b05"></a>
## `json_get_alloc_funcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc_fn` | `@json_malloc_t` | Receives the current callback used to allocate Jansson memory blocks. † |
| `free_fn` | `@json_free_t` | Receives the current callback used to release Jansson memory blocks. † |

```c
void json_get_alloc_funcs ( json_malloc_t * malloc_fn , json_free_t * free_fn )
```

**Native result:** `void`.

**Call shape [`json_get_alloc_funcs`](../document.lm2#L65901):**

```lm2
document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
```

**C implementation:** [memory.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-89)

Source: [jansson.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-409) · [LMX adapter: document.lm2:65895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65895)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:409 (jansson: json_get_alloc_funcs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-409) · [LMX adapter: document.lm2:65895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65895)


<a id="method-capi_26df8d67bd5428e0"></a>
## `json_get_alloc_funcs2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc_fn` | `@json_malloc_t` | Receives the current callback used to allocate Jansson memory blocks. † |
| `realloc_fn` | `@json_realloc_t` | Receives the current callback used to resize Jansson memory blocks. † |
| `free_fn` | `@json_free_t` | Receives the current callback used to release Jansson memory blocks. † |

```c
void json_get_alloc_funcs2 ( json_malloc_t * malloc_fn , json_realloc_t * realloc_fn , json_free_t * free_fn )
```

**Native result:** `void`.

**Call shape [`json_get_alloc_funcs2`](../document.lm2#L65914):**

```lm2
document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

**C implementation:** [memory.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-95)

Source: [jansson.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-413) · [LMX adapter: document.lm2:65906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65906)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:413 (jansson: json_get_alloc_funcs2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-413) · [LMX adapter: document.lm2:65906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65906)


<a id="method-capi_f7915f7939ceff4e"></a>
## `json_incref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `@json_t`.

```c
static JSON_INLINE json_t * json_incref ( json_t * json )
```

**Native result:** `JSON_INLINE json_t *`.

**Call shape [`json_incref`](../document.lm2#L66400):**

```lm2
document\json\jansson\incref(input_json)
```

**Implementation in header:** [jansson.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:66395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66395)

Source: [jansson.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:66395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66395)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:122 (jansson: json_incref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:66395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66395)


<a id="method-capi_a7cffc64e44397ab"></a>
## `json_integer`

integer **

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `json_int_t` | Integer value stored in the JSON number. † |

**LMX result type:** `@json_t`.

```c
json_t * json_integer ( json_int_t value )
```

**Native result:** `json_t *`.

**Call shape [`json_integer`](../document.lm2#L65555):**

```lm2
document\json\jansson\integer(input_value)
```

**C implementation:** [value.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-884)

Source: [value.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-882) · [jansson.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-101) · [LMX adapter: document.lm2:65549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:101 (jansson: json_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-101) · [LMX adapter: document.lm2:65549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65549)


<a id="method-capi_3f0516e89a24bbe6"></a>
## `json_integer_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `integer` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `json_int_t` | Integer value stored in the JSON number. † |

**LMX result type:** `int`.

```c
int json_integer_set ( json_t * integer , json_int_t value )
```

**Native result:** `int`.

**Call shape [`json_integer_set`](../document.lm2#L66087):**

```lm2
document\json\jansson\integer_set(input_integer input_value)
```

**C implementation:** [value.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-901)

Source: [jansson.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-321) · [LMX adapter: document.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66080)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:321 (jansson: json_integer_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-321) · [LMX adapter: document.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66080)


<a id="method-capi_a25c15bc972eb10a"></a>
## `json_integer_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `integer` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `json_int_t`.

```c
json_int_t json_integer_value ( const json_t * integer )
```

**Native result:** `json_int_t`.

**Call shape [`json_integer_value`](../document.lm2#L66289):**

```lm2
document\json\jansson\integer_value(input_integer)
```

**C implementation:** [value.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-894)

Source: [jansson.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-313) · [LMX adapter: document.lm2:66284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66284)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:313 (jansson: json_integer_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-313) · [LMX adapter: document.lm2:66284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66284)


<a id="method-capi_acbecc7c12490e3c"></a>
## `json_load_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `callback` | `json_load_callback_t` | Supplies JSON input bytes to the decoder and reports how many bytes were read. † |
| `data` | `@` | Application state passed unchanged to the JSON read or write callback. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_load_callback ( json_load_callback_t callback , void * data , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_load_callback`](../document.lm2#L65711):**

```lm2
document\json\jansson\load_callback(input_callback input_data input_flags input_error)
```

**C implementation:** [load.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1081)

Source: [jansson.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-376) · [LMX adapter: document.lm2:65698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65698)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:376 (jansson: json_load_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-376) · [LMX adapter: document.lm2:65698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65698)


<a id="method-capi_36896f715ddbdb93"></a>
## `json_load_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_load_file ( const char * path , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_load_file`](../document.lm2#L65650):**

```lm2
document\json\jansson\load_file(input_path input_flags input_error)
```

**C implementation:** [load.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1031)

Source: [jansson.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-374) · [LMX adapter: document.lm2:65640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65640)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:374 (jansson: json_load_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-374) · [LMX adapter: document.lm2:65640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65640)


<a id="method-capi_5bf3eaac1de535e5"></a>
## `json_loadb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @char` | JSON text bytes to parse; the supplied length defines the input. † |
| `buflen` | `size_t` | Length of the JSON input buffer in bytes. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_loadb ( const char * buffer , size_t buflen , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_loadb`](../document.lm2#L65666):**

```lm2
document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
```

**C implementation:** [load.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-943)

Source: [jansson.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-368) · [LMX adapter: document.lm2:65655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65655)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:368 (jansson: json_loadb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-368) · [LMX adapter: document.lm2:65655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65655)


<a id="method-capi_e3b35f6ca70aec5d"></a>
## `json_loadf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@FILE` | Input data consumed by the operation. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_loadf ( FILE * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_loadf`](../document.lm2#L65750):**

```lm2
document\json\jansson\loadf(input_input input_flags input_error)
```

**C implementation:** [load.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-968)

Source: [jansson.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-370) · [LMX adapter: document.lm2:65740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65740)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:370 (jansson: json_loadf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-370) · [LMX adapter: document.lm2:65740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65740)


<a id="method-capi_28c0cf96ce9ee470"></a>
## `json_loadfd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `int` | Open file descriptor from which JSON text is read. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_loadfd ( int input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_loadfd`](../document.lm2#L65693):**

```lm2
document\json\jansson\loadfd(input_input input_flags input_error)
```

**C implementation:** [load.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1003)

Source: [jansson.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-372) · [LMX adapter: document.lm2:65683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65683)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:372 (jansson: json_loadfd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-372) · [LMX adapter: document.lm2:65683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65683)


<a id="method-capi_3e2b03b8970c9712"></a>
## `json_loads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @char` | Input data consumed by the operation. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_loads ( const char * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_loads`](../document.lm2#L65636):**

```lm2
document\json\jansson\loads(input_input input_flags input_error)
```

**C implementation:** [load.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-902)

Source: [jansson.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-366) · [LMX adapter: document.lm2:65626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65626)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:366 (jansson: json_loads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-366) · [LMX adapter: document.lm2:65626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65626)

<a id="scenario-data_jansson_strict_decode"></a>
**Reject duplicate keys and decode Unicode**

Reject duplicate keys so that two mode fields produce an error instead of silently choosing the last value. Then parse a valid document containing the Unicode escape \u03b1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/jansson.lm2"

JanssonStrictDecode:
    return: int
    run:
        []char:
            duplicateKeysJson := "{\"mode\":\"safe\",\"mode\":\"fast\"}\0"
            validJson := "{\"name\":\"\\u03b1\",\"count\":42}\0"
            nameKey := "name\0"
            countKey := "count\0"
        @document\json\jansson\json_t: invalid := document\json\loads(@duplicateKeysJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
        Standard\assert(invalid = 0)
        @document\json\jansson\json_t: root := document\json\loads(@validJson[0], JanssonNative\JSON_REJECT_DUPLICATES(), 0)
        Standard\assert(root != 0)
        const: @char: name := document\json\string_value(document\json\object_get(root, @nameKey[0]))
        Standard\assert(name != 0 && Standard\strcmp(name, "α") = 0)
        Standard\assert(document\json\integer_value(document\json\object_get(root, @countKey[0])) = 42)
        Standard\assert(Standard\strcmp(name "α") = 0)
        Standard\puts("decoded name: α")
        document\json\decref(root)
        return: 0
```

The duplicate-key document is rejected. The valid document yields the string α and count 42; the string belongs to the tree and is read before that tree is released.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d45d771b27ee3a11"></a>
## `json_null`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_null ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_null`](../document.lm2#L66220):**

```lm2
document\json\jansson\null()
```

**C implementation:** [value.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-986)

Source: [jansson.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-106) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:106 (jansson: json_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-106) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)


<a id="method-capi_d3554a9c0c990f82"></a>
## `json_number_value`

number **

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `double`.

```c
double json_number_value ( const json_t * json )
```

**Native result:** `double`.

**Call shape [`json_number_value`](../document.lm2#L66299):**

```lm2
document\json\jansson\number_value(input_json)
```

**C implementation:** [value.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-965)

Source: [value.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-963) · [jansson.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-315) · [LMX adapter: document.lm2:66293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66293)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:315 (jansson: json_number_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-315) · [LMX adapter: document.lm2:66293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66293)


<a id="method-capi_df3b87cba35b0d34"></a>
## `json_object`

construction, destruction, reference counting

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_object ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_object`](../document.lm2#L66226):**

```lm2
document\json\jansson\object()
```

**C implementation:** [value.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-65)

Source: [jansson.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-93) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204) · [jansson.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-95) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:95 (jansson: json_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-95) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)


<a id="method-capi_200ba5602528a847"></a>
## `json_object_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_clear ( json_t * object )
```

**Native result:** `int`.

**Call shape [`json_object_clear`](../document.lm2#L66469):**

```lm2
document\json\jansson\object_clear(input_object)
```

**C implementation:** [value.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-181)

Source: [jansson.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-200) · [LMX adapter: document.lm2:66464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66464)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:200 (jansson: json_object_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-200) · [LMX adapter: document.lm2:66464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66464)


<a id="method-capi_4da1123788a4be94"></a>
## `json_object_del`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |

**LMX result type:** `int`.

```c
int json_object_del ( json_t * object , const char * key )
```

**Native result:** `int`.

**Call shape [`json_object_del`](../document.lm2#L65926):**

```lm2
document\json\jansson\object_del(input_object input_key)
```

**C implementation:** [value.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-164)

Source: [jansson.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-198) · [LMX adapter: document.lm2:65919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:198 (jansson: json_object_del)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-198) · [LMX adapter: document.lm2:65919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65919)


<a id="method-capi_d9b3ba101d370768"></a>
## `json_object_deln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `int`.

```c
int json_object_deln ( json_t * object , const char * key , size_t key_len )
```

**Native result:** `int`.

**Call shape [`json_object_deln`](../document.lm2#L66003):**

```lm2
document\json\jansson\object_deln(input_object input_key input_key_len)
```

**C implementation:** [value.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-171)

Source: [jansson.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-199) · [LMX adapter: document.lm2:65994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65994)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:199 (jansson: json_object_deln)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-199) · [LMX adapter: document.lm2:65994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65994)


<a id="method-capi_afffdcd3a11c9e43"></a>
## `json_object_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |

**LMX result type:** `@json_t`.

```c
json_t * json_object_get ( const json_t * object , const char * key ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_object_get`](../document.lm2#L65762):**

```lm2
document\json\jansson\object_get(input_object input_key)
```

**C implementation:** [value.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-100)

Source: [jansson.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-189) · [LMX adapter: document.lm2:65755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65755)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:189 (jansson: json_object_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-189) · [LMX adapter: document.lm2:65755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65755)


<a id="method-capi_1642e37251124437"></a>
## `json_object_getn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `@json_t`.

```c
json_t * json_object_getn ( const json_t * object , const char * key , size_t key_len ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_object_getn`](../document.lm2#L65789):**

```lm2
document\json\jansson\object_getn(input_object input_key input_key_len)
```

**C implementation:** [value.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-107)

Source: [jansson.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-191) · [LMX adapter: document.lm2:65780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65780)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:191 (jansson: json_object_getn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-191) · [LMX adapter: document.lm2:65780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65780)


<a id="method-capi_e72b38bd02231c31"></a>
## `json_object_iter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `@`.

```c
void * json_object_iter ( json_t * object )
```

**Native result:** `void *`.

**Call shape [`json_object_iter`](../document.lm2#L66478):**

```lm2
document\json\jansson\object_iter(input_object)
```

**C implementation:** [value.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-288)

Source: [jansson.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-205) · [LMX adapter: document.lm2:66473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66473)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:205 (jansson: json_object_iter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-205) · [LMX adapter: document.lm2:66473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66473)


<a id="method-capi_a9f9ed56186d5497"></a>
## `json_object_iter_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |

**LMX result type:** `@`.

```c
void * json_object_iter_at ( json_t * object , const char * key )
```

**Native result:** `void *`.

**Call shape [`json_object_iter_at`](../document.lm2#L65937):**

```lm2
document\json\jansson\object_iter_at(input_object input_key)
```

**C implementation:** [value.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-298)

Source: [jansson.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-206) · [LMX adapter: document.lm2:65930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65930)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:206 (jansson: json_object_iter_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-206) · [LMX adapter: document.lm2:65930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65930)


<a id="method-capi_16bd40e6dde5530b"></a>
## `json_object_iter_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |

**LMX result type:** `const: @char`.

```c
const char * json_object_iter_key ( void * iter )
```

**Native result:** `const char *`.

**Call shape [`json_object_iter_key`](../document.lm2#L66242):**

```lm2
document\json\jansson\object_iter_key(input_iter)
```

**C implementation:** [value.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-318)

Source: [jansson.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-209) · [LMX adapter: document.lm2:66237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66237)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:209 (jansson: json_object_iter_key)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-209) · [LMX adapter: document.lm2:66237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66237)


<a id="method-capi_194636187f291866"></a>
## `json_object_iter_key_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |

**LMX result type:** `size_t`.

```c
size_t json_object_iter_key_len ( void * iter )
```

**Native result:** `size_t`.

**Call shape [`json_object_iter_key_len`](../document.lm2#L66260):**

```lm2
document\json\jansson\object_iter_key_len(input_iter)
```

**C implementation:** [value.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-325)

Source: [jansson.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-210) · [LMX adapter: document.lm2:66255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66255)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:210 (jansson: json_object_iter_key_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-210) · [LMX adapter: document.lm2:66255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66255)


<a id="method-capi_b18e5190b4f150a7"></a>
## `json_object_iter_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |

**LMX result type:** `@`.

```c
void * json_object_iter_next ( json_t * object , void * iter )
```

**Native result:** `void *`.

**Call shape [`json_object_iter_next`](../document.lm2#L66099):**

```lm2
document\json\jansson\object_iter_next(input_object input_iter)
```

**C implementation:** [value.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-308)

Source: [jansson.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-208) · [LMX adapter: document.lm2:66092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66092)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:208 (jansson: json_object_iter_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-208) · [LMX adapter: document.lm2:66092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66092)


<a id="method-capi_bc4ba060d23de549"></a>
## `json_object_iter_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_iter_set ( json_t * object , void * iter , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_iter_set`](../document.lm2#L66113):**

```lm2
document\json\jansson\object_iter_set(input_object input_iter input_value)
```

**Implementation in header:** [jansson.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66104)

Source: [jansson.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66104)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:267 (jansson: json_object_iter_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66104)


<a id="method-capi_1ad545e32d6ba13e"></a>
## `json_object_iter_set_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_iter_set_new ( json_t * object , void * iter , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_iter_set_new`](../document.lm2#L66120):**

```lm2
document\json\jansson\object_iter_set_new(input_object input_iter input_value)
```

**C implementation:** [value.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-339)

Source: [jansson.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-212) · [LMX adapter: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66104)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:212 (jansson: json_object_iter_set_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-212) · [LMX adapter: document.lm2:66104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66104)


<a id="method-capi_a0e6b0b13694788d"></a>
## `json_object_iter_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |

**LMX result type:** `@json_t`.

```c
json_t * json_object_iter_value ( void * iter )
```

**Native result:** `json_t *`.

**Call shape [`json_object_iter_value`](../document.lm2#L66251):**

```lm2
document\json\jansson\object_iter_value(input_iter)
```

**C implementation:** [value.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-332)

Source: [jansson.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-211) · [LMX adapter: document.lm2:66246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:211 (jansson: json_object_iter_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-211) · [LMX adapter: document.lm2:66246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66246)


<a id="method-capi_df16e3d0369d958f"></a>
## `json_object_key_to_iter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @char` | Key pointer previously returned by the object iterator, used to recover that iterator. † |

**LMX result type:** `@`.

```c
void * json_object_key_to_iter ( const char * key )
```

**Native result:** `void *`.

**Call shape [`json_object_key_to_iter`](../document.lm2#L65447):**

```lm2
document\json\jansson\object_key_to_iter(input_key)
```

**C implementation:** [value.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-349)

Source: [jansson.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-207) · [LMX adapter: document.lm2:65442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65442)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:207 (jansson: json_object_key_to_iter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-207) · [LMX adapter: document.lm2:65442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65442)


<a id="method-capi_907532dff4e6022c"></a>
## `json_object_seed`

getters, setters, manipulation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `size_t` | Seed mixed into the hash calculation. † |

```c
void json_object_seed ( size_t seed )
```

**Native result:** `void`.

**Call shape [`json_object_seed`](../document.lm2#L66507):**

```lm2
document\json\jansson\object_seed(input_seed)
```

<a id="worked-capi_907532dff4e6022c"></a>
**LMX example · `json_object_seed`**

Count calls to `object_seed` while processing the next item.

```lm2
if: hasItem
    document\json\jansson\object_seed(seed)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

Fall back to a thread-unsafe version

</details>

**C implementation — source variants:** [hashtable_seed.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-199) · [hashtable_seed.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-220) · [hashtable_seed.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-247) · [hashtable_seed.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-267)

Source: [hashtable_seed.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-266) · [jansson.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-185) · [LMX adapter: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66502) · [jansson.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-187) · [LMX adapter: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66502)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:187 (jansson: json_object_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-187) · [LMX adapter: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66502)


<a id="method-capi_6926838d71aa1297"></a>
## `json_object_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_set ( json_t * object , const char * key , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_set`](../document.lm2#L65968):**

```lm2
document\json\jansson\object_set(input_object input_key input_value)
```

**Implementation in header:** [jansson.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)

Source: [jansson.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:248 (jansson: json_object_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)


<a id="method-capi_a1600c98a4ec8a45"></a>
## `json_object_set_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_set_new ( json_t * object , const char * key , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_set_new`](../document.lm2#L65975):**

```lm2
document\json\jansson\object_set_new(input_object input_key input_value)
```

**C implementation:** [value.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-146)

Source: [jansson.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-193) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:193 (jansson: json_object_set_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-193) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)


<a id="method-capi_9fa00a26348d6396"></a>
## `json_object_set_new_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_set_new_nocheck ( json_t * object , const char * key , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_set_new_nocheck`](../document.lm2#L65982):**

```lm2
document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
```

**C implementation:** [value.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-117)

Source: [jansson.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-195) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:195 (jansson: json_object_set_new_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-195) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)


<a id="method-capi_db2cdf4417e59ae4"></a>
## `json_object_set_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_set_nocheck ( json_t * object , const char * key , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_set_nocheck`](../document.lm2#L65989):**

```lm2
document\json\jansson\object_set_nocheck(input_object input_key input_value)
```

**Implementation in header:** [jansson.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)

Source: [jansson.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:257 (jansson: json_object_set_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:65959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65959)


<a id="method-capi_604d5b2e90993f06"></a>
## `json_object_setn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_setn ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_setn`](../document.lm2#L66039):**

```lm2
document\json\jansson\object_setn(input_object input_key input_key_len input_value)
```

**Implementation in header:** [jansson.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)

Source: [jansson.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:252 (jansson: json_object_setn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)


<a id="method-capi_0832371603b01bc9"></a>
## `json_object_setn_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_setn_new ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_setn_new`](../document.lm2#L66047):**

```lm2
document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
```

**C implementation:** [value.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-155)

Source: [jansson.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-194) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:194 (jansson: json_object_setn_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-194) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)


<a id="method-capi_7a445da625e4a061"></a>
## `json_object_setn_new_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_setn_new_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_setn_new_nocheck`](../document.lm2#L66055):**

```lm2
document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
```

**C implementation:** [value.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-125)

Source: [jansson.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-196) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:196 (jansson: json_object_setn_new_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-196) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)


<a id="method-capi_ed03800cc7758b22"></a>
## `json_object_setn_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const: @char` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_setn_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_setn_nocheck`](../document.lm2#L66063):**

```lm2
document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
```

**Implementation in header:** [jansson.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)

Source: [jansson.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:262 (jansson: json_object_setn_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:66028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66028)


<a id="method-capi_7a1ab211076e92c9"></a>
## `json_object_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `size_t`.

```c
size_t json_object_size ( const json_t * object )
```

**Native result:** `size_t`.

**Call shape [`json_object_size`](../document.lm2#L66308):**

```lm2
document\json\jansson\object_size(input_object)
```

<a id="worked-capi_7a1ab211076e92c9"></a>
**LMX example · `json_object_size`**

Compare the result of `object_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\json\jansson\object_size(object)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [value.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-90)

Source: [jansson.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-188) · [LMX adapter: document.lm2:66303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66303)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:188 (jansson: json_object_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-188) · [LMX adapter: document.lm2:66303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66303)


<a id="method-capi_8cf319e82df3b81f"></a>
## `json_object_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_update ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape [`json_object_update`](../document.lm2#L66424):**

```lm2
document\json\jansson\object_update(input_object input_other)
```

**C implementation:** [value.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-193)

Source: [jansson.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-201) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:201 (jansson: json_object_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-201) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_96450ad155847e8d"></a>
## `json_object_update_existing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_update_existing ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape [`json_object_update_existing`](../document.lm2#L66430):**

```lm2
document\json\jansson\object_update_existing(input_object input_other)
```

**C implementation:** [value.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-209)

Source: [jansson.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-202) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:202 (jansson: json_object_update_existing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-202) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_d53ae2f80899f516"></a>
## `json_object_update_existing_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_update_existing_new ( json_t * object , json_t * other )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_update_existing_new`](../document.lm2#L66436):**

```lm2
document\json\jansson\object_update_existing_new(input_object input_other)
```

**Implementation in header:** [jansson.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

Source: [jansson.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:277 (jansson: json_object_update_existing_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_12b42e93aae5309c"></a>
## `json_object_update_missing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_update_missing ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape [`json_object_update_missing`](../document.lm2#L66442):**

```lm2
document\json\jansson\object_update_missing(input_object input_other)
```

**C implementation:** [value.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-225)

Source: [jansson.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-203) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:203 (jansson: json_object_update_missing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-203) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_f9b786af0ae451a1"></a>
## `json_object_update_missing_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_update_missing_new ( json_t * object , json_t * other )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_update_missing_new`](../document.lm2#L66448):**

```lm2
document\json\jansson\object_update_missing_new(input_object input_other)
```

**Implementation in header:** [jansson.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

Source: [jansson.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:283 (jansson: json_object_update_missing_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_246acb6a7ed3e814"></a>
## `json_object_update_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_update_new ( json_t * object , json_t * other )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_update_new`](../document.lm2#L66454):**

```lm2
document\json\jansson\object_update_new(input_object input_other)
```

**Implementation in header:** [jansson.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

Source: [jansson.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:271 (jansson: json_object_update_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_8668468f258e04fe"></a>
## `json_object_update_recursive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `other` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_update_recursive ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape [`json_object_update_recursive`](../document.lm2#L66460):**

```lm2
document\json\jansson\object_update_recursive(input_object input_other)
```

**C implementation:** [value.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-276)

Source: [jansson.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-204) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:204 (jansson: json_object_update_recursive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-204) · [LMX adapter: document.lm2:66418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66418)


<a id="method-capi_e79c0d07a7e298e0"></a>
## `json_pack`

pack, unpack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Jansson packing format describing the JSON containers and values to build from the arguments. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@json_t`.

```c
json_t * json_pack ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call form `json_pack`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-885)

Source: [jansson.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-324) · [LMX description: acoustic_jansson.lmx:148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148) · [jansson.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-326) · [LMX description: acoustic_jansson.lmx:148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:326 (jansson: json_pack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-326) · [LMX description: acoustic_jansson.lmx:148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148)


<a id="method-capi_71617a4fd8e6cc18"></a>
## `json_pack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | Packing option word retained by the format scanner; the current packing implementation defines no active flag behavior. † |
| `fmt` | `const: @char` | Jansson packing format describing the JSON containers and values to build from the arguments. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@json_t`.

```c
json_t * json_pack_ex ( json_error_t * error , size_t flags , const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call form `json_pack_ex`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-874)

Source: [jansson.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-327) · [LMX description: acoustic_jansson.lmx:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-149)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:327 (jansson: json_pack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-327) · [LMX description: acoustic_jansson.lmx:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-149)


<a id="method-capi_e4e86c2173006d3f"></a>
## `json_real`

real **

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `double` | Floating-point value stored in the JSON number. † |

**LMX result type:** `@json_t`.

```c
json_t * json_real ( double value )
```

**Native result:** `json_t *`.

**Call shape [`json_real`](../document.lm2#L65472):**

```lm2
document\json\jansson\real(input_value)
```

**C implementation:** [value.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-922)

Source: [value.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-920) · [jansson.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-102) · [LMX adapter: document.lm2:65466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65466)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:102 (jansson: json_real)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-102) · [LMX adapter: document.lm2:65466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65466)


<a id="method-capi_9c55e11a69a4709e"></a>
## `json_real_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `real` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `double` | Floating-point value stored in the JSON number. † |

**LMX result type:** `int`.

```c
int json_real_set ( json_t * real , double value )
```

**Native result:** `int`.

**Call shape [`json_real_set`](../document.lm2#L66075):**

```lm2
document\json\jansson\real_set(input_real input_value)
```

**C implementation:** [value.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-944)

Source: [jansson.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-322) · [LMX adapter: document.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66068)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:322 (jansson: json_real_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-322) · [LMX adapter: document.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66068)


<a id="method-capi_ddeb70d6e46238df"></a>
## `json_real_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `real` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `double`.

```c
double json_real_value ( const json_t * real )
```

**Native result:** `double`.

**Call shape [`json_real_value`](../document.lm2#L66317):**

```lm2
document\json\jansson\real_value(input_real)
```

**C implementation:** [value.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-937)

Source: [jansson.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-314) · [LMX adapter: document.lm2:66312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66312)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:314 (jansson: json_real_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-314) · [LMX adapter: document.lm2:66312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66312)


<a id="method-capi_e4c39e7be7f1d60f"></a>
## `json_set_alloc_funcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc_fn` | `json_malloc_t` | Callback used to allocate Jansson memory blocks. † |
| `free_fn` | `json_free_t` | Callback used to release Jansson memory blocks. † |

```c
void json_set_alloc_funcs ( json_malloc_t malloc_fn , json_free_t free_fn )
```

**Native result:** `void`.

**Call shape [`json_set_alloc_funcs`](../document.lm2#L65722):**

```lm2
document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
```

**C implementation:** [memory.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-76)

Source: [jansson.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-408) · [LMX adapter: document.lm2:65716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65716)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:408 (jansson: json_set_alloc_funcs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-408) · [LMX adapter: document.lm2:65716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65716)


<a id="method-capi_b8d9340d0ff3b406"></a>
## `json_set_alloc_funcs2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc_fn` | `json_malloc_t` | Callback used to allocate Jansson memory blocks. † |
| `realloc_fn` | `json_realloc_t` | Callback used to resize Jansson memory blocks. † |
| `free_fn` | `json_free_t` | Callback used to release Jansson memory blocks. † |

```c
void json_set_alloc_funcs2 ( json_malloc_t malloc_fn , json_realloc_t realloc_fn , json_free_t free_fn )
```

**Native result:** `void`.

**Call shape [`json_set_alloc_funcs2`](../document.lm2#L65735):**

```lm2
document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

**C implementation:** [memory.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-82)

Source: [jansson.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-411) · [LMX adapter: document.lm2:65727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65727)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:411 (jansson: json_set_alloc_funcs2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-411) · [LMX adapter: document.lm2:65727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65727)


<a id="method-capi_f40f7612785b2f6b"></a>
## `json_sprintf`

sprintf

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@json_t`.

```c
json_t * json_sprintf ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 2 ) ) )
```

**Native result:** `json_t *`.

**Call form `json_sprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [value.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-871)

Source: [jansson.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-340) · [LMX description: acoustic_jansson.lmx:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156) · [jansson.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-342) · [LMX description: acoustic_jansson.lmx:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:342 (jansson: json_sprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-342) · [LMX description: acoustic_jansson.lmx:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156)


<a id="method-capi_a7e78d2668b00673"></a>
## `json_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `@json_t`.

```c
json_t * json_string ( const char * value )
```

**Native result:** `json_t *`.

**Call shape [`json_string`](../document.lm2#L65456):**

```lm2
document\json\jansson\string(input_value)
```

**C implementation:** [value.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-751)

Source: [jansson.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-97) · [LMX adapter: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65451)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:97 (jansson: json_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-97) · [LMX adapter: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65451)


<a id="method-capi_096d9072c0f40e04"></a>
## `json_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `size_t`.

```c
size_t json_string_length ( const json_t * string )
```

**Native result:** `size_t`.

**Call shape [`json_string_length`](../document.lm2#L66335):**

```lm2
document\json\jansson\string_length(input_string)
```

**C implementation:** [value.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-772)

Source: [jansson.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-312) · [LMX adapter: document.lm2:66330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66330)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:312 (jansson: json_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-312) · [LMX adapter: document.lm2:66330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66330)


<a id="method-capi_8731e3f85109456f"></a>
## `json_string_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `@json_t`.

```c
json_t * json_string_nocheck ( const char * value )
```

**Native result:** `json_t *`.

**Call shape [`json_string_nocheck`](../document.lm2#L65461):**

```lm2
document\json\jansson\string_nocheck(input_value)
```

**C implementation:** [value.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-735)

Source: [jansson.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-99) · [LMX adapter: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65451)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:99 (jansson: json_string_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-99) · [LMX adapter: document.lm2:65451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65451)


<a id="method-capi_674aba17385188a5"></a>
## `json_string_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `int`.

```c
int json_string_set ( json_t * string , const char * value )
```

**Native result:** `int`.

**Call shape [`json_string_set`](../document.lm2#L65948):**

```lm2
document\json\jansson\string_set(input_string input_value)
```

**C implementation:** [value.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-805)

Source: [jansson.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-317) · [LMX adapter: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65941)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:317 (jansson: json_string_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-317) · [LMX adapter: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65941)


<a id="method-capi_e93ebcd9c60f22c9"></a>
## `json_string_set_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `int`.

```c
int json_string_set_nocheck ( json_t * string , const char * value )
```

**Native result:** `int`.

**Call shape [`json_string_set_nocheck`](../document.lm2#L65954):**

```lm2
document\json\jansson\string_set_nocheck(input_string input_value)
```

**C implementation:** [value.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-779)

Source: [jansson.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-319) · [LMX adapter: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65941)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:319 (jansson: json_string_set_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-319) · [LMX adapter: document.lm2:65941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65941)


<a id="method-capi_dfce0d50b6d9b57d"></a>
## `json_string_setn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `int`.

```c
int json_string_setn ( json_t * string , const char * value , size_t len )
```

**Native result:** `int`.

**Call shape [`json_string_setn`](../document.lm2#L66016):**

```lm2
document\json\jansson\string_setn(input_string input_value input_len)
```

**C implementation:** [value.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-812)

Source: [jansson.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-318) · [LMX adapter: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66007)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:318 (jansson: json_string_setn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-318) · [LMX adapter: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66007)


<a id="method-capi_8d5ae43ddf530b53"></a>
## `json_string_setn_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `int`.

```c
int json_string_setn_nocheck ( json_t * string , const char * value , size_t len )
```

**Native result:** `int`.

**Call shape [`json_string_setn_nocheck`](../document.lm2#L66023):**

```lm2
document\json\jansson\string_setn_nocheck(input_string input_value input_len)
```

**C implementation:** [value.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-786)

Source: [jansson.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-320) · [LMX adapter: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66007)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:320 (jansson: json_string_setn_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-320) · [LMX adapter: document.lm2:66007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66007)


<a id="method-capi_109b988686584608"></a>
## `json_string_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `const: @char`.

```c
const char * json_string_value ( const json_t * string )
```

**Native result:** `const char *`.

**Call shape [`json_string_value`](../document.lm2#L66326):**

```lm2
document\json\jansson\string_value(input_string)
```

**C implementation:** [value.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-765)

Source: [jansson.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-311) · [LMX adapter: document.lm2:66321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66321)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:311 (jansson: json_string_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-311) · [LMX adapter: document.lm2:66321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66321)


<a id="method-capi_a64763c3bd53caa7"></a>
## `json_stringn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `@json_t`.

```c
json_t * json_stringn ( const char * value , size_t len )
```

**Native result:** `json_t *`.

**Call shape [`json_stringn`](../document.lm2#L65615):**

```lm2
document\json\jansson\stringn(input_value input_len)
```

**C implementation:** [value.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-758)

Source: [jansson.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-98) · [LMX adapter: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:98 (jansson: json_stringn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-98) · [LMX adapter: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)


<a id="method-capi_0a007480efc1010f"></a>
## `json_stringn_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `@json_t`.

```c
json_t * json_stringn_nocheck ( const char * value , size_t len )
```

**Native result:** `json_t *`.

**Call shape [`json_stringn_nocheck`](../document.lm2#L65621):**

```lm2
document\json\jansson\stringn_nocheck(input_value input_len)
```

**C implementation:** [value.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-742)

Source: [jansson.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-100) · [LMX adapter: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:100 (jansson: json_stringn_nocheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-100) · [LMX adapter: document.lm2:65608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65608)


<a id="method-capi_6226aa7f87b4e3c0"></a>
## `json_true`

simple values **

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_true ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_true`](../document.lm2#L66232):**

```lm2
document\json\jansson\true()
```

**C implementation:** [value.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-976)

Source: [value.c:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-974) · [jansson.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-103) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:103 (jansson: json_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-103) · [LMX adapter: document.lm2:66204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66204)


<a id="method-capi_17c5e2a3a6a0f997"></a>
## `json_unpack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `fmt` | `const: @char` | Jansson unpacking format describing expected JSON structure and extracted values. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int json_unpack ( json_t * root , const char * fmt , ... )
```

**Native result:** `int`.

**Call form `json_unpack`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-947)

Source: [jansson.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-335) · [LMX description: acoustic_jansson.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:335 (jansson: json_unpack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-335) · [LMX description: acoustic_jansson.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-169)


<a id="method-capi_9a3840dc1fb199cd"></a>
## `json_unpack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | JSON_VALIDATE_ONLY and JSON_STRICT options controlling validation-only and strict unpacking. † |
| `fmt` | `const: @char` | Jansson unpacking format describing expected JSON structure and extracted values. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int json_unpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , ... )
```

**Native result:** `int`.

**Call form `json_unpack_ex`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-935)

Source: [jansson.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-336) · [LMX description: acoustic_jansson.lmx:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-170)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:336 (jansson: json_unpack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-336) · [LMX description: acoustic_jansson.lmx:170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-170)


<a id="method-capi_f55b97655a34bc95"></a>
## `json_vpack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | Packing option word retained by the format scanner; the current packing implementation defines no active flag behavior. † |
| `fmt` | `const: @char` | Jansson packing format describing the JSON containers and values to build from the arguments. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@json_t`.

```c
json_t * json_vpack_ex ( json_error_t * error , size_t flags , const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_vpack_ex`](../document.lm2#L65890):**

```lm2
document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
```

**C implementation:** [pack_unpack.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-839)

Source: [jansson.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-329) · [LMX adapter: document.lm2:65877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65877)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:329 (jansson: json_vpack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-329) · [LMX adapter: document.lm2:65877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65877)


<a id="method-capi_7f75ac2d2c3ad6b4"></a>
## `json_vsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@json_t`.

```c
json_t * json_vsprintf ( const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 0 ) ) )
```

**Native result:** `json_t *`.

**Call shape [`json_vsprintf`](../document.lm2#L65678):**

```lm2
document\json\jansson\vsprintf(input_fmt input_ap)
```

**C implementation:** [value.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-839)

Source: [jansson.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-344) · [LMX adapter: document.lm2:65671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65671)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:344 (jansson: json_vsprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-344) · [LMX adapter: document.lm2:65671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65671)


<a id="method-capi_2f16ad575d7351f6"></a>
## `json_vunpack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | JSON_VALIDATE_ONLY and JSON_STRICT options controlling validation-only and strict unpacking. † |
| `fmt` | `const: @char` | Jansson unpacking format describing expected JSON structure and extracted values. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int json_vunpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , va_list ap )
```

**Native result:** `int`.

**Call shape [`json_vunpack_ex`](../document.lm2#L66138):**

```lm2
document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
```

**C implementation:** [pack_unpack.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-896)

Source: [jansson.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-337) · [LMX adapter: document.lm2:66125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66125)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jansson.h:337 (jansson: json_vunpack_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-337) · [LMX adapter: document.lm2:66125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66125)
