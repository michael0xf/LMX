# acoustic:jansson — method reference

Pinned source version: `2.15.1`. License: MIT AND LicenseRef-Lucent-dtoa-permissive AND LicenseRef-lookup3-Public-Domain.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

Source-grounded example from the component help. Expected result: 0. Execution: NOT_RUN.

**Call shape [`jansson_version_cmp`](../document.lm2#L64811):**

```lm2
document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [version.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-16)

Source: [jansson.h:419](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: jansson_version_cmp](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)


<a id="method-capi_6219d15ac036be8f"></a>
## `jansson_version_str`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * jansson_version_str ( void )
```

runtime version checking

**Native result:** `const char *`.

**Call shape [`jansson_version_str`](../document.lm2#L65492):**

```lm2
document\json\jansson\jansson_version_str()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [version.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-14)

Source: [jansson.h:416](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L416) · [jansson.h:418](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: jansson_version_str](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)


<a id="method-capi_93fa6a62ecd0e15c"></a>
## `json_array`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_array ( void )
```

array **

**Native result:** `json_t *`.

**Call shape [`json_array`](../document.lm2#L65501):**

```lm2
document\json\jansson\array()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [value.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-433)

Source: [value.c:431](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L431) · [jansson.h:96](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)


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

**Call shape [`json_array_append`](../document.lm2#L65679):**

```lm2
document\json\jansson\array_append(input_array input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303)

Source: [jansson.h:303](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_append](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)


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

**Call shape [`json_array_append_new`](../document.lm2#L65685):**

```lm2
document\json\jansson\array_append_new(input_array input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-533)

Source: [jansson.h:293](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_append_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)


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

**Call shape [`json_array_clear`](../document.lm2#L65668):**

```lm2
document\json\jansson\array_clear(input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-607)

Source: [jansson.h:296](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_clear](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)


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

**Call shape [`json_array_extend`](../document.lm2#L65659):**

```lm2
document\json\jansson\array_extend(input_array input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-622)

Source: [jansson.h:297](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_extend](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)


<a id="method-capi_0fdd7fd9f7c002e2"></a>
## `json_array_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `index` | `size_t` | Zero-based position of the array element to access, replace, remove, or insert before. † |

**LMX result type:** `@json_t`.

```c
json_t * json_array_get ( const json_t * array , size_t index ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_array_get`](../document.lm2#L65154):**

```lm2
document\json\jansson\array_get(input_array input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-468)

Source: [jansson.h:290](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_get](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)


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

**Call shape [`json_array_insert`](../document.lm2#L65455):**

```lm2
document\json\jansson\array_insert(input_array input_ind input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307)

Source: [jansson.h:307](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_insert](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)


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

**Call shape [`json_array_insert_new`](../document.lm2#L65475):**

```lm2
document\json\jansson\array_insert_new(input_array input_index input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-556)

Source: [jansson.h:294](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_insert_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)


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

**Call shape [`json_array_remove`](../document.lm2#L65441):**

```lm2
document\json\jansson\array_remove(input_array input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-586)

Source: [jansson.h:295](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_remove](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)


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

**Call shape [`json_array_set`](../document.lm2#L65462):**

```lm2
document\json\jansson\array_set(input_array input_ind input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299)

Source: [jansson.h:299](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)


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

**Call shape [`json_array_set_new`](../document.lm2#L65482):**

```lm2
document\json\jansson\array_set_new(input_array input_index input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-480)

Source: [jansson.h:292](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_set_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)


<a id="method-capi_304891d655ed20f0"></a>
## `json_array_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `size_t`.

```c
size_t json_array_size ( const json_t * array )
```

**Native result:** `size_t`.

**Call shape [`json_array_size`](../document.lm2#L65571):**

```lm2
document\json\jansson\array_size(input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-461)

Source: [jansson.h:289](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_array_size](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)


<a id="method-capi_7f90e103d223f411"></a>
## `json_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `@json_t`.

```c
json_t * json_copy ( json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

copying

copying **

**Native result:** `json_t *`.

**Call shape [`json_copy`](../document.lm2#L65783):**

```lm2
document\json\jansson\copy(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1058)

Source: [value.c:1056](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1056) · [jansson.h:351](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L351) · [jansson.h:353](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L353)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_copy](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L353)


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

**Call shape [`json_decref`](../document.lm2#L65702):**

```lm2
document\json\jansson\decref(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131)

Source: [jansson.h:131](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_decref](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)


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

**Call shape [`json_decrefp`](../document.lm2#L65792):**

```lm2
document\json\jansson\decrefp(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137)

Source: [jansson.h:137](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_decrefp](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)


<a id="method-capi_8bffdc5ee66d3cd2"></a>
## `json_deep_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `@json_t`.

```c
json_t * json_deep_copy ( const json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_deep_copy`](../document.lm2#L65647):**

```lm2
document\json\jansson\deep_copy(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1082)

Source: [jansson.h:354](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_deep_copy](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)


<a id="method-capi_67f111ced3c6be18"></a>
## `json_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

```c
void json_delete ( json_t * json )
```

do not call json_delete directly

deletion **

**Native result:** `void`.

**Call shape [`json_delete`](../document.lm2#L65708):**

```lm2
document\json\jansson\delete(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-993)

Source: [value.c:991](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L991) · [jansson.h:128](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L128) · [jansson.h:129](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L129)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_delete](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L129)


<a id="method-capi_af4b923613ae09d9"></a>
## `json_dump_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `callback` | `json_dump_callback_t` | Consumes successive chunks of serialized JSON text and reports write success or failure. † |
| `data` | `@` | Application state passed unchanged to the JSON read or write callback. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dump_callback ( const json_t * json , json_dump_callback_t callback , void * data , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dump_callback`](../document.lm2#L65112):**

```lm2
document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dump.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-483)

Source: [jansson.h:399](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_dump_callback](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)


<a id="method-capi_ef98f85adcfbd30b"></a>
## `json_dump_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dump_file ( const json_t * json , const char * path , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dump_file`](../document.lm2#L65069):**

```lm2
document\json\jansson\dump_file(input_json input_path input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dump.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-468)

Source: [jansson.h:398](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_dump_file](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)


<a id="method-capi_1a40d491e65c96a6"></a>
## `json_dumpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `buffer` | `@char` | Destination byte buffer for the serialized JSON text. † |
| `size` | `size_t` | Capacity of buffer in bytes; the function reports the required serialized size. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `size_t`.

```c
size_t json_dumpb ( const json_t * json , char * buffer , size_t size , size_t flags )
```

**Native result:** `size_t`.

**Call shape [`json_dumpb`](../document.lm2#L65142):**

```lm2
document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dump.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-451)

Source: [jansson.h:395](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_dumpb](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)


<a id="method-capi_1fde950fe44ebfe5"></a>
## `json_dumpf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `output` | `@FILE` | C file stream used by the operation. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dumpf ( const json_t * json , FILE * output , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dumpf`](../document.lm2#L65126):**

```lm2
document\json\jansson\dumpf(input_json input_output input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dump.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-460)

Source: [jansson.h:396](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_dumpf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)


<a id="method-capi_6edc1ef179b468ac"></a>
## `json_dumpfd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `output` | `int` | Open file descriptor receiving the serialized JSON text. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `int`.

```c
int json_dumpfd ( const json_t * json , int output , size_t flags )
```

**Native result:** `int`.

**Call shape [`json_dumpfd`](../document.lm2#L65096):**

```lm2
document\json\jansson\dumpfd(input_json input_output input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dump.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-464)

Source: [jansson.h:397](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_dumpfd](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)


<a id="method-capi_b9156ccd2ddf1730"></a>
## `json_dumps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `flags` | `size_t` | JSON encoding options such as indentation, compact form, key sorting, and ASCII escaping. † |

**LMX result type:** `@char`.

```c
char * json_dumps ( const json_t * json , size_t flags ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `char *`.

**Call shape [`json_dumps`](../document.lm2#L65165):**

```lm2
document\json\jansson\dumps(input_json input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dump.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-428)

Source: [jansson.h:394](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_dumps](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)


<a id="method-capi_c0c2021a34cf995c"></a>
## `json_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value1` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value2` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_equal ( const json_t * value1 , const json_t * value2 )
```

equality

equality **

**Native result:** `int`.

**Call shape [`json_equal`](../document.lm2#L65638):**

```lm2
document\json\jansson\equal(input_value1 input_value2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1022)

Source: [value.c:1020](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1020) · [jansson.h:347](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L347) · [jansson.h:349](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L349)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_equal](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L349)


<a id="method-capi_3e7862ae784863ec"></a>
## `json_error_code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@const_json_error_t` | Existing error record from which the encoded error code is extracted. † |

**LMX result type:** `enum_json_error_code`.

```c
static JSON_INLINE enum json_error_code json_error_code ( const json_error_t * e )
```

**Native result:** `JSON_INLINE enum json_error_code`.

**Call shape [`json_error_code`](../document.lm2#L65561):**

```lm2
document\json\jansson\error_code(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181)

Source: [jansson.h:181](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_error_code](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)


<a id="method-capi_e8a81c1c0eb2c33b"></a>
## `json_false`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_false ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_false`](../document.lm2#L65506):**

```lm2
document\json\jansson\false()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [value.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-981)

Source: [jansson.h:104](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_false](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)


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

**Call shape [`json_get_alloc_funcs`](../document.lm2#L65192):**

```lm2
document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [memory.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-89)

Source: [jansson.h:409](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_get_alloc_funcs](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)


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

**Call shape [`json_get_alloc_funcs2`](../document.lm2#L65205):**

```lm2
document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [memory.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-95)

Source: [jansson.h:413](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_get_alloc_funcs2](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)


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

**Call shape [`json_incref`](../document.lm2#L65694):**

```lm2
document\json\jansson\incref(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122)

Source: [jansson.h:122](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_incref](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)


<a id="method-capi_a7cffc64e44397ab"></a>
## `json_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `json_int_t` | Integer value stored in the JSON number. † |

**LMX result type:** `@json_t`.

```c
json_t * json_integer ( json_int_t value )
```

integer **

**Native result:** `json_t *`.

**Call shape [`json_integer`](../document.lm2#L64862):**

```lm2
document\json\jansson\integer(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-884)

Source: [value.c:882](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L882) · [jansson.h:101](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_integer](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)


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

**Call shape [`json_integer_set`](../document.lm2#L65378):**

```lm2
document\json\jansson\integer_set(input_integer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-901)

Source: [jansson.h:321](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_integer_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)


<a id="method-capi_a25c15bc972eb10a"></a>
## `json_integer_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `integer` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `json_int_t`.

```c
json_int_t json_integer_value ( const json_t * integer )
```

**Native result:** `json_int_t`.

**Call shape [`json_integer_value`](../document.lm2#L65580):**

```lm2
document\json\jansson\integer_value(input_integer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-894)

Source: [jansson.h:313](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_integer_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)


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

**Call shape [`json_load_callback`](../document.lm2#L65005):**

```lm2
document\json\jansson\load_callback(input_callback input_data input_flags input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [load.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1081)

Source: [jansson.h:376](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_load_callback](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)


<a id="method-capi_36896f715ddbdb93"></a>
## `json_load_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_load_file ( const char * path , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_load_file`](../document.lm2#L64947):**

```lm2
document\json\jansson\load_file(input_path input_flags input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [load.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1031)

Source: [jansson.h:374](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_load_file](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)


<a id="method-capi_5bf3eaac1de535e5"></a>
## `json_loadb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_char_ptr` | JSON text bytes to parse; the supplied length defines the input. † |
| `buflen` | `size_t` | Length of the JSON input buffer in bytes. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_loadb ( const char * buffer , size_t buflen , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_loadb`](../document.lm2#L64963):**

```lm2
document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [load.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-943)

Source: [jansson.h:368](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_loadb](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)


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

**Call shape [`json_loadf`](../document.lm2#L65043):**

```lm2
document\json\jansson\loadf(input_input input_flags input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [load.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-968)

Source: [jansson.h:370](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_loadf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)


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

**Call shape [`json_loadfd`](../document.lm2#L64989):**

```lm2
document\json\jansson\loadfd(input_input input_flags input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [load.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1003)

Source: [jansson.h:372](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_loadfd](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)


<a id="method-capi_3e2b03b8970c9712"></a>
## `json_loads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_char_ptr` | Input data consumed by the operation. † |
| `flags` | `size_t` | JSON decoding options such as duplicate-key rejection, end-of-input checks, and accepted root values. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |

**LMX result type:** `@json_t`.

```c
json_t * json_loads ( const char * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_loads`](../document.lm2#L64934):**

```lm2
document\json\jansson\loads(input_input input_flags input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [load.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-902)

Source: [jansson.h:366](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_loads](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)


<a id="method-capi_d45d771b27ee3a11"></a>
## `json_null`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_null ( void )
```

**Native result:** `json_t *`.

**Call shape [`json_null`](../document.lm2#L65511):**

```lm2
document\json\jansson\null()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [value.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-986)

Source: [jansson.h:106](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_null](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)


<a id="method-capi_d3554a9c0c990f82"></a>
## `json_number_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `double`.

```c
double json_number_value ( const json_t * json )
```

number **

**Native result:** `double`.

**Call shape [`json_number_value`](../document.lm2#L65590):**

```lm2
document\json\jansson\number_value(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-965)

Source: [value.c:963](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L963) · [jansson.h:315](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_number_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)


<a id="method-capi_df3b87cba35b0d34"></a>
## `json_object`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_object ( void )
```

construction, destruction, reference counting

**Native result:** `json_t *`.

**Call shape [`json_object`](../document.lm2#L65517):**

```lm2
document\json\jansson\object()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [value.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-65)

Source: [jansson.h:93](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L93) · [jansson.h:95](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)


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

**Call shape [`json_object_clear`](../document.lm2#L65764):**

```lm2
document\json\jansson\object_clear(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-181)

Source: [jansson.h:200](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_clear](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)


<a id="method-capi_4da1123788a4be94"></a>
## `json_object_del`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |

**LMX result type:** `int`.

```c
int json_object_del ( json_t * object , const char * key )
```

**Native result:** `int`.

**Call shape [`json_object_del`](../document.lm2#L65217):**

```lm2
document\json\jansson\object_del(input_object input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-164)

Source: [jansson.h:198](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_del](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)


<a id="method-capi_d9b3ba101d370768"></a>
## `json_object_deln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `int`.

```c
int json_object_deln ( json_t * object , const char * key , size_t key_len )
```

**Native result:** `int`.

**Call shape [`json_object_deln`](../document.lm2#L65294):**

```lm2
document\json\jansson\object_deln(input_object input_key input_key_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-171)

Source: [jansson.h:199](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_deln](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)


<a id="method-capi_afffdcd3a11c9e43"></a>
## `json_object_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |

**LMX result type:** `@json_t`.

```c
json_t * json_object_get ( const json_t * object , const char * key ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_object_get`](../document.lm2#L65055):**

```lm2
document\json\jansson\object_get(input_object input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-100)

Source: [jansson.h:189](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_get](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)


<a id="method-capi_1642e37251124437"></a>
## `json_object_getn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |

**LMX result type:** `@json_t`.

```c
json_t * json_object_getn ( const json_t * object , const char * key , size_t key_len ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_object_getn`](../document.lm2#L65082):**

```lm2
document\json\jansson\object_getn(input_object input_key input_key_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-107)

Source: [jansson.h:191](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_getn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)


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

**Call shape [`json_object_iter`](../document.lm2#L65773):**

```lm2
document\json\jansson\object_iter(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-288)

Source: [jansson.h:205](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)


<a id="method-capi_a9f9ed56186d5497"></a>
## `json_object_iter_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |

**LMX result type:** `@`.

```c
void * json_object_iter_at ( json_t * object , const char * key )
```

**Native result:** `void *`.

**Call shape [`json_object_iter_at`](../document.lm2#L65228):**

```lm2
document\json\jansson\object_iter_at(input_object input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-298)

Source: [jansson.h:206](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_at](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)


<a id="method-capi_16bd40e6dde5530b"></a>
## `json_object_iter_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@` | Existing object-member iterator identifying the current key/value entry. † |

**LMX result type:** `const_char_ptr`.

```c
const char * json_object_iter_key ( void * iter )
```

**Native result:** `const char *`.

**Call shape [`json_object_iter_key`](../document.lm2#L65533):**

```lm2
document\json\jansson\object_iter_key(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-318)

Source: [jansson.h:209](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_key](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)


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

**Call shape [`json_object_iter_key_len`](../document.lm2#L65551):**

```lm2
document\json\jansson\object_iter_key_len(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-325)

Source: [jansson.h:210](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_key_len](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)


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

**Call shape [`json_object_iter_next`](../document.lm2#L65390):**

```lm2
document\json\jansson\object_iter_next(input_object input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-308)

Source: [jansson.h:208](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_next](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)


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

**Call shape [`json_object_iter_set`](../document.lm2#L65404):**

```lm2
document\json\jansson\object_iter_set(input_object input_iter input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267)

Source: [jansson.h:267](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)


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

**Call shape [`json_object_iter_set_new`](../document.lm2#L65411):**

```lm2
document\json\jansson\object_iter_set_new(input_object input_iter input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-339)

Source: [jansson.h:212](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_set_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)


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

**Call shape [`json_object_iter_value`](../document.lm2#L65542):**

```lm2
document\json\jansson\object_iter_value(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-332)

Source: [jansson.h:211](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_iter_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)


<a id="method-capi_df16e3d0369d958f"></a>
## `json_object_key_to_iter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Key pointer previously returned by the object iterator, used to recover that iterator. † |

**LMX result type:** `@`.

```c
void * json_object_key_to_iter ( const char * key )
```

**Native result:** `void *`.

**Call shape [`json_object_key_to_iter`](../document.lm2#L64742):**

```lm2
document\json\jansson\object_key_to_iter(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-349)

Source: [jansson.h:207](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_key_to_iter](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)


<a id="method-capi_907532dff4e6022c"></a>
## `json_object_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `size_t` | Seed mixed into the hash calculation. † |

```c
void json_object_seed ( size_t seed )
```

getters, setters, manipulation

Fall back to a thread-unsafe version

**Native result:** `void`.

**Call shape [`json_object_seed`](../document.lm2#L65802):**

```lm2
document\json\jansson\object_seed(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [hashtable_seed.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-199) · [hashtable_seed.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-220) · [hashtable_seed.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-247) · [hashtable_seed.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-267)

Source: [hashtable_seed.c:266](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/hashtable_seed.c#L266) · [jansson.h:185](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L185) · [jansson.h:187](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L187)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_seed](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L187)


<a id="method-capi_6926838d71aa1297"></a>
## `json_object_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_set ( json_t * object , const char * key , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_set`](../document.lm2#L65259):**

```lm2
document\json\jansson\object_set(input_object input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248)

Source: [jansson.h:248](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)


<a id="method-capi_a1600c98a4ec8a45"></a>
## `json_object_set_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_set_new ( json_t * object , const char * key , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_set_new`](../document.lm2#L65266):**

```lm2
document\json\jansson\object_set_new(input_object input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-146)

Source: [jansson.h:193](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_set_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)


<a id="method-capi_9fa00a26348d6396"></a>
## `json_object_set_new_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_set_new_nocheck ( json_t * object , const char * key , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_set_new_nocheck`](../document.lm2#L65273):**

```lm2
document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-117)

Source: [jansson.h:195](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_set_new_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)


<a id="method-capi_db2cdf4417e59ae4"></a>
## `json_object_set_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_set_nocheck ( json_t * object , const char * key , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_set_nocheck`](../document.lm2#L65280):**

```lm2
document\json\jansson\object_set_nocheck(input_object input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257)

Source: [jansson.h:257](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_set_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)


<a id="method-capi_604d5b2e90993f06"></a>
## `json_object_setn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_setn ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_setn`](../document.lm2#L65330):**

```lm2
document\json\jansson\object_setn(input_object input_key input_key_len input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252)

Source: [jansson.h:252](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_setn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)


<a id="method-capi_0832371603b01bc9"></a>
## `json_object_setn_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_setn_new ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_setn_new`](../document.lm2#L65338):**

```lm2
document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-155)

Source: [jansson.h:194](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_setn_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)


<a id="method-capi_7a445da625e4a061"></a>
## `json_object_setn_new_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
int json_object_setn_new_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `int`.

**Call shape [`json_object_setn_new_nocheck`](../document.lm2#L65346):**

```lm2
document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-125)

Source: [jansson.h:196](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_setn_new_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)


<a id="method-capi_ed03800cc7758b22"></a>
## `json_object_setn_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `key` | `const_char_ptr` | String key selecting the object member to read, change, or remove. † |
| `key_len` | `size_t` | Length or extent of the data referenced by `key`. † |
| `value` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `int`.

```c
static JSON_INLINE int json_object_setn_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape [`json_object_setn_nocheck`](../document.lm2#L65354):**

```lm2
document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262)

Source: [jansson.h:262](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_setn_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)


<a id="method-capi_7a1ab211076e92c9"></a>
## `json_object_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `size_t`.

```c
size_t json_object_size ( const json_t * object )
```

**Native result:** `size_t`.

**Call shape [`json_object_size`](../document.lm2#L65599):**

```lm2
document\json\jansson\object_size(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-90)

Source: [jansson.h:188](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_size](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)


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

**Call shape [`json_object_update`](../document.lm2#L65719):**

```lm2
document\json\jansson\object_update(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-193)

Source: [jansson.h:201](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)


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

**Call shape [`json_object_update_existing`](../document.lm2#L65725):**

```lm2
document\json\jansson\object_update_existing(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-209)

Source: [jansson.h:202](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update_existing](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)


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

**Call shape [`json_object_update_existing_new`](../document.lm2#L65731):**

```lm2
document\json\jansson\object_update_existing_new(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277)

Source: [jansson.h:277](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update_existing_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)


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

**Call shape [`json_object_update_missing`](../document.lm2#L65737):**

```lm2
document\json\jansson\object_update_missing(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-225)

Source: [jansson.h:203](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update_missing](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)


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

**Call shape [`json_object_update_missing_new`](../document.lm2#L65743):**

```lm2
document\json\jansson\object_update_missing_new(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283)

Source: [jansson.h:283](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update_missing_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)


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

**Call shape [`json_object_update_new`](../document.lm2#L65749):**

```lm2
document\json\jansson\object_update_new(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jansson.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271)

Source: [jansson.h:271](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update_new](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)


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

**Call shape [`json_object_update_recursive`](../document.lm2#L65755):**

```lm2
document\json\jansson\object_update_recursive(input_object input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-276)

Source: [jansson.h:204](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_object_update_recursive](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)


<a id="method-capi_e79c0d07a7e298e0"></a>
## `json_pack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Jansson packing format describing the JSON containers and values to build from the arguments. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@json_t`.

```c
json_t * json_pack ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

pack, unpack

**Native result:** `json_t *`.

**Call form `json_pack`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-885)

Source: [jansson.h:324](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L324) · [jansson.h:326](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_pack](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)


<a id="method-capi_71617a4fd8e6cc18"></a>
## `json_pack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | Packing option word retained by the format scanner; the current packing implementation defines no active flag behavior. † |
| `fmt` | `const_char_ptr` | Jansson packing format describing the JSON containers and values to build from the arguments. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@json_t`.

```c
json_t * json_pack_ex ( json_error_t * error , size_t flags , const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call form `json_pack_ex`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-874)

Source: [jansson.h:327](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_pack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)


<a id="method-capi_e4e86c2173006d3f"></a>
## `json_real`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `double` | Floating-point value stored in the JSON number. † |

**LMX result type:** `@json_t`.

```c
json_t * json_real ( double value )
```

real **

**Native result:** `json_t *`.

**Call shape [`json_real`](../document.lm2#L64787):**

```lm2
document\json\jansson\real(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-922)

Source: [value.c:920](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L920) · [jansson.h:102](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_real](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)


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

**Call shape [`json_real_set`](../document.lm2#L65366):**

```lm2
document\json\jansson\real_set(input_real input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-944)

Source: [jansson.h:322](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_real_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)


<a id="method-capi_ddeb70d6e46238df"></a>
## `json_real_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `real` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `double`.

```c
double json_real_value ( const json_t * real )
```

**Native result:** `double`.

**Call shape [`json_real_value`](../document.lm2#L65608):**

```lm2
document\json\jansson\real_value(input_real)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-937)

Source: [jansson.h:314](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_real_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)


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

**Call shape [`json_set_alloc_funcs`](../document.lm2#L65016):**

```lm2
document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [memory.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-76)

Source: [jansson.h:408](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_set_alloc_funcs](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)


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

**Call shape [`json_set_alloc_funcs2`](../document.lm2#L65029):**

```lm2
document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [memory.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-82)

Source: [jansson.h:411](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_set_alloc_funcs2](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)


<a id="method-capi_f40f7612785b2f6b"></a>
## `json_sprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@json_t`.

```c
json_t * json_sprintf ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 2 ) ) )
```

sprintf

**Native result:** `json_t *`.

**Call form `json_sprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [value.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-871)

Source: [jansson.h:340](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L340) · [jansson.h:342](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_sprintf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)


<a id="method-capi_a7e78d2668b00673"></a>
## `json_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `@json_t`.

```c
json_t * json_string ( const char * value )
```

**Native result:** `json_t *`.

**Call shape [`json_string`](../document.lm2#L64751):**

```lm2
document\json\jansson\string(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-751)

Source: [jansson.h:97](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)


<a id="method-capi_096d9072c0f40e04"></a>
## `json_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `size_t`.

```c
size_t json_string_length ( const json_t * string )
```

**Native result:** `size_t`.

**Call shape [`json_string_length`](../document.lm2#L65626):**

```lm2
document\json\jansson\string_length(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-772)

Source: [jansson.h:312](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_length](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)


<a id="method-capi_8731e3f85109456f"></a>
## `json_string_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `@json_t`.

```c
json_t * json_string_nocheck ( const char * value )
```

**Native result:** `json_t *`.

**Call shape [`json_string_nocheck`](../document.lm2#L64756):**

```lm2
document\json\jansson\string_nocheck(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-735)

Source: [jansson.h:99](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)


<a id="method-capi_674aba17385188a5"></a>
## `json_string_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `int`.

```c
int json_string_set ( json_t * string , const char * value )
```

**Native result:** `int`.

**Call shape [`json_string_set`](../document.lm2#L65239):**

```lm2
document\json\jansson\string_set(input_string input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-805)

Source: [jansson.h:317](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_set](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)


<a id="method-capi_e93ebcd9c60f22c9"></a>
## `json_string_set_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |

**LMX result type:** `int`.

```c
int json_string_set_nocheck ( json_t * string , const char * value )
```

**Native result:** `int`.

**Call shape [`json_string_set_nocheck`](../document.lm2#L65245):**

```lm2
document\json\jansson\string_set_nocheck(input_string input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-779)

Source: [jansson.h:319](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_set_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)


<a id="method-capi_dfce0d50b6d9b57d"></a>
## `json_string_setn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `int`.

```c
int json_string_setn ( json_t * string , const char * value , size_t len )
```

**Native result:** `int`.

**Call shape [`json_string_setn`](../document.lm2#L65307):**

```lm2
document\json\jansson\string_setn(input_string input_value input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-812)

Source: [jansson.h:318](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_setn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)


<a id="method-capi_8d5ae43ddf530b53"></a>
## `json_string_setn_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `int`.

```c
int json_string_setn_nocheck ( json_t * string , const char * value , size_t len )
```

**Native result:** `int`.

**Call shape [`json_string_setn_nocheck`](../document.lm2#L65314):**

```lm2
document\json\jansson\string_setn_nocheck(input_string input_value input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-786)

Source: [jansson.h:320](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_setn_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)


<a id="method-capi_109b988686584608"></a>
## `json_string_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `@const_json_t` | JSON value: an object, array, string, number, Boolean or null value. † |

**LMX result type:** `const_char_ptr`.

```c
const char * json_string_value ( const json_t * string )
```

**Native result:** `const char *`.

**Call shape [`json_string_value`](../document.lm2#L65617):**

```lm2
document\json\jansson\string_value(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-765)

Source: [jansson.h:311](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_string_value](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)


<a id="method-capi_a64763c3bd53caa7"></a>
## `json_stringn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `@json_t`.

```c
json_t * json_stringn ( const char * value , size_t len )
```

**Native result:** `json_t *`.

**Call shape [`json_stringn`](../document.lm2#L64914):**

```lm2
document\json\jansson\stringn(input_value input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-758)

Source: [jansson.h:98](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_stringn](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)


<a id="method-capi_0a007480efc1010f"></a>
## `json_stringn_nocheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | String bytes used to create or replace the JSON string; checked variants validate UTF-8. † |
| `len` | `size_t` | Number of input string bytes, allowing embedded zero bytes. † |

**LMX result type:** `@json_t`.

```c
json_t * json_stringn_nocheck ( const char * value , size_t len )
```

**Native result:** `json_t *`.

**Call shape [`json_stringn_nocheck`](../document.lm2#L64920):**

```lm2
document\json\jansson\stringn_nocheck(input_value input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-742)

Source: [jansson.h:100](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_stringn_nocheck](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)


<a id="method-capi_6226aa7f87b4e3c0"></a>
## `json_true`

### Arguments

No arguments.

**LMX result type:** `@json_t`.

```c
json_t * json_true ( void )
```

simple values **

**Native result:** `json_t *`.

**Call shape [`json_true`](../document.lm2#L65523):**

```lm2
document\json\jansson\true()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [value.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-976)

Source: [value.c:974](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L974) · [jansson.h:103](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_true](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)


<a id="method-capi_17c5e2a3a6a0f997"></a>
## `json_unpack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `fmt` | `const_char_ptr` | Jansson unpacking format describing expected JSON structure and extracted values. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int json_unpack ( json_t * root , const char * fmt , ... )
```

**Native result:** `int`.

**Call form `json_unpack`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-947)

Source: [jansson.h:335](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_unpack](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)


<a id="method-capi_9a3840dc1fb199cd"></a>
## `json_unpack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | JSON_VALIDATE_ONLY and JSON_STRICT options controlling validation-only and strict unpacking. † |
| `fmt` | `const_char_ptr` | Jansson unpacking format describing expected JSON structure and extracted values. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int json_unpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , ... )
```

**Native result:** `int`.

**Call form `json_unpack_ex`:** variadic arguments require a finite typed specialization

**C implementation:** [pack_unpack.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-935)

Source: [jansson.h:336](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_unpack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)


<a id="method-capi_f55b97655a34bc95"></a>
## `json_vpack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | Packing option word retained by the format scanner; the current packing implementation defines no active flag behavior. † |
| `fmt` | `const_char_ptr` | Jansson packing format describing the JSON containers and values to build from the arguments. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@json_t`.

```c
json_t * json_vpack_ex ( json_error_t * error , size_t flags , const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape [`json_vpack_ex`](../document.lm2#L65181):**

```lm2
document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pack_unpack.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-839)

Source: [jansson.h:329](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_vpack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)


<a id="method-capi_7f75ac2d2c3ad6b4"></a>
## `json_vsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@json_t`.

```c
json_t * json_vsprintf ( const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 0 ) ) )
```

**Native result:** `json_t *`.

**Call shape [`json_vsprintf`](../document.lm2#L64975):**

```lm2
document\json\jansson\vsprintf(input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [value.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-839)

Source: [jansson.h:344](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_vsprintf](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)


<a id="method-capi_2f16ad575d7351f6"></a>
## `json_vunpack_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@json_t` | JSON value: an object, array, string, number, Boolean or null value. † |
| `error` | `@json_error_t` | Optional destination for the failure code, source position, and diagnostic text. † |
| `flags` | `size_t` | JSON_VALIDATE_ONLY and JSON_STRICT options controlling validation-only and strict unpacking. † |
| `fmt` | `const_char_ptr` | Jansson unpacking format describing expected JSON structure and extracted values. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int json_vunpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , va_list ap )
```

**Native result:** `int`.

**Call shape [`json_vunpack_ex`](../document.lm2#L65429):**

```lm2
document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pack_unpack.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-896)

Source: [jansson.h:337](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jansson: json_vunpack_ex](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)
