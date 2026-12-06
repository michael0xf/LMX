# acoustic:jansson — method reference

Pinned source version: `2.15.1`. License: MIT AND LicenseRef-Lucent-dtoa-permissive AND LicenseRef-lookup3-Public-Domain.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_49f65f3906c14e7d"></a>
## `jansson_version_cmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `major` | `int` | Parameter of the source C declaration. |
| `minor` | `int` | Parameter of the source C declaration. |
| `micro` | `int` | Parameter of the source C declaration. |

```c
int jansson_version_cmp ( int major , int minor , int micro )
```

**Native result:** `int`.

**LMX example:**

```lm2
document\json\jansson\jansson_version_cmp(2; 15; 1)
```

Source-grounded example from the component help. Expected result: 0. Execution: NOT_RUN.

**Call shape:**

```lm2
document\json\jansson\jansson_version_cmp(major := input_major; minor := input_minor; micro := input_micro)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:419](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6219d15ac036be8f"></a>
## `jansson_version_str`

### Arguments

No arguments.

```c
const char * jansson_version_str ( void )
```

runtime version checking

**Native result:** `const char *`.

**Call shape:**

```lm2
document\json\jansson\jansson_version_str()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [jansson.h:416](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L416) · [jansson.h:418](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)


<a id="method-capi_93fa6a62ecd0e15c"></a>
## `json_array`

### Arguments

No arguments.

```c
json_t * json_array ( void )
```

array **

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\array()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [value.c:431](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L431) · [jansson.h:96](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)


<a id="method-capi_869cd83e6124370b"></a>
## `json_array_append`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_array_append ( json_t * array , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\array_append(array := input_array; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:303](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dcde2798940ca59e"></a>
## `json_array_append_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_array_append_new ( json_t * array , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\array_append_new(array := input_array; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:293](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aaee72289201d4b0"></a>
## `json_array_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |

```c
int json_array_clear ( json_t * array )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\array_clear(array := input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:296](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3929a38ea37369b5"></a>
## `json_array_extend`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
int json_array_extend ( json_t * array , json_t * other )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\array_extend(array := input_array; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:297](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0fdd7fd9f7c002e2"></a>
## `json_array_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `const json_t *` | Parameter of the source C declaration. |
| `index` | `size_t` | Parameter of the source C declaration. |

```c
json_t * json_array_get ( const json_t * array , size_t index ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\array_get(array := input_array; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:290](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e746b9dd76031947"></a>
## `json_array_insert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `ind` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_array_insert ( json_t * array , size_t ind , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\array_insert(array := input_array; ind := input_ind; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:307](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91fadc09aa8bb619"></a>
## `json_array_insert_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `index` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_array_insert_new ( json_t * array , size_t index , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\array_insert_new(array := input_array; index := input_index; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:294](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d40ab37dd578ba11"></a>
## `json_array_remove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `index` | `size_t` | Parameter of the source C declaration. |

```c
int json_array_remove ( json_t * array , size_t index )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\array_remove(array := input_array; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:295](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb6cf46792a72f6e"></a>
## `json_array_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `ind` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_array_set ( json_t * array , size_t ind , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\array_set(array := input_array; ind := input_ind; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:299](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_013046d98d4bfcf6"></a>
## `json_array_set_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `json_t *` | Parameter of the source C declaration. |
| `index` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_array_set_new ( json_t * array , size_t index , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\array_set_new(array := input_array; index := input_index; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:292](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_304891d655ed20f0"></a>
## `json_array_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `array` | `const json_t *` | Parameter of the source C declaration. |

```c
size_t json_array_size ( const json_t * array )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\json\jansson\array_size(array := input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:289](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f90e103d223f411"></a>
## `json_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
json_t * json_copy ( json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

copying

copying **

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\copy(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [value.c:1056](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1056) · [jansson.h:351](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L351) · [jansson.h:353](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L353)


<a id="method-capi_708542bb97f5a051"></a>
## `json_decref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE void json_decref ( json_t * json )
```

**Native result:** `JSON_INLINE void`.

**Call shape:**

```lm2
document\json\jansson\decref(json := input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:131](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d295399b7bf484e"></a>
## `json_decrefp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `json_t * *` | Parameter of the source C declaration. |

```c
static JSON_INLINE void json_decrefp ( json_t * * json )
```

**Native result:** `JSON_INLINE void`.

**Call shape:**

```lm2
document\json\jansson\decrefp(json := input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:137](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bffdc5ee66d3cd2"></a>
## `json_deep_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `const json_t *` | Parameter of the source C declaration. |

```c
json_t * json_deep_copy ( const json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\deep_copy(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:354](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67f111ced3c6be18"></a>
## `json_delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `json_t *` | Parameter of the source C declaration. |

```c
void json_delete ( json_t * json )
```

do not call json_delete directly

deletion **

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jansson\delete(json := input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [value.c:991](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L991) · [jansson.h:128](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L128) · [jansson.h:129](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L129)


<a id="method-capi_af4b923613ae09d9"></a>
## `json_dump_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |
| `callback` | `json_dump_callback_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |

```c
int json_dump_callback ( const json_t * json , json_dump_callback_t callback , void * data , size_t flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\dump_callback(json := input_json; callback := input_callback; data := input_data; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:399](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef98f85adcfbd30b"></a>
## `json_dump_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |

```c
int json_dump_file ( const json_t * json , const char * path , size_t flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\dump_file(json := input_json; path := input_path; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:398](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a40d491e65c96a6"></a>
## `json_dumpb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |

```c
size_t json_dumpb ( const json_t * json , char * buffer , size_t size , size_t flags )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\json\jansson\dumpb(json := input_json; buffer := input_buffer; size := input_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:395](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fde950fe44ebfe5"></a>
## `json_dumpf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |
| `output` | `FILE *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |

```c
int json_dumpf ( const json_t * json , FILE * output , size_t flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\dumpf(json := input_json; output := input_output; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:396](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6edc1ef179b468ac"></a>
## `json_dumpfd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |
| `output` | `int` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |

```c
int json_dumpfd ( const json_t * json , int output , size_t flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\dumpfd(json := input_json; output := input_output; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:397](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9156ccd2ddf1730"></a>
## `json_dumps`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |

```c
char * json_dumps ( const json_t * json , size_t flags ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `char *`.

**Call shape:**

```lm2
document\json\jansson\dumps(json := input_json; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:394](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0c2021a34cf995c"></a>
## `json_equal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value1` | `const json_t *` | Parameter of the source C declaration. |
| `value2` | `const json_t *` | Parameter of the source C declaration. |

```c
int json_equal ( const json_t * value1 , const json_t * value2 )
```

equality

equality **

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\equal(value1 := input_value1; value2 := input_value2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [value.c:1020](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1020) · [jansson.h:347](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L347) · [jansson.h:349](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L349)


<a id="method-capi_3e7862ae784863ec"></a>
## `json_error_code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `const json_error_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE enum json_error_code json_error_code ( const json_error_t * e )
```

**Native result:** `JSON_INLINE enum json_error_code`.

**Call shape:**

```lm2
document\json\jansson\error_code(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:181](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8a81c1c0eb2c33b"></a>
## `json_false`

### Arguments

No arguments.

```c
json_t * json_false ( void )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\false()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [jansson.h:104](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50943e125e697b05"></a>
## `json_get_alloc_funcs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `malloc_fn` | `json_malloc_t *` | Parameter of the source C declaration. |
| `free_fn` | `json_free_t *` | Parameter of the source C declaration. |

```c
void json_get_alloc_funcs ( json_malloc_t * malloc_fn , json_free_t * free_fn )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jansson\get_alloc_funcs(malloc_fn := input_malloc_fn; free_fn := input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:409](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26df8d67bd5428e0"></a>
## `json_get_alloc_funcs2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `malloc_fn` | `json_malloc_t *` | Parameter of the source C declaration. |
| `realloc_fn` | `json_realloc_t *` | Parameter of the source C declaration. |
| `free_fn` | `json_free_t *` | Parameter of the source C declaration. |

```c
void json_get_alloc_funcs2 ( json_malloc_t * malloc_fn , json_realloc_t * realloc_fn , json_free_t * free_fn )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jansson\get_alloc_funcs2(malloc_fn := input_malloc_fn; realloc_fn := input_realloc_fn; free_fn := input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:413](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7915f7939ceff4e"></a>
## `json_incref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE json_t * json_incref ( json_t * json )
```

**Native result:** `JSON_INLINE json_t *`.

**Call shape:**

```lm2
document\json\jansson\incref(json := input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:122](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7cffc64e44397ab"></a>
## `json_integer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `json_int_t` | Parameter of the source C declaration. |

```c
json_t * json_integer ( json_int_t value )
```

integer **

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\integer(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [value.c:882](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L882) · [jansson.h:101](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)


<a id="method-capi_3f0516e89a24bbe6"></a>
## `json_integer_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `integer` | `json_t *` | Parameter of the source C declaration. |
| `value` | `json_int_t` | Parameter of the source C declaration. |

```c
int json_integer_set ( json_t * integer , json_int_t value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\integer_set(integer := input_integer; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:321](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a25c15bc972eb10a"></a>
## `json_integer_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `integer` | `const json_t *` | Parameter of the source C declaration. |

```c
json_int_t json_integer_value ( const json_t * integer )
```

**Native result:** `json_int_t`.

**Call shape:**

```lm2
document\json\jansson\integer_value(integer := input_integer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:313](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_acbecc7c12490e3c"></a>
## `json_load_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `callback` | `json_load_callback_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |

```c
json_t * json_load_callback ( json_load_callback_t callback , void * data , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\load_callback(callback := input_callback; data := input_data; flags := input_flags; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:376](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36896f715ddbdb93"></a>
## `json_load_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |

```c
json_t * json_load_file ( const char * path , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\load_file(path := input_path; flags := input_flags; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:374](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5bf3eaac1de535e5"></a>
## `json_loadb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |

```c
json_t * json_loadb ( const char * buffer , size_t buflen , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\loadb(buffer := input_buffer; buflen := input_buflen; flags := input_flags; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:368](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e3b35f6ca70aec5d"></a>
## `json_loadf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `FILE *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |

```c
json_t * json_loadf ( FILE * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\loadf(input := input_input; flags := input_flags; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:370](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28c0cf96ce9ee470"></a>
## `json_loadfd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `int` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |

```c
json_t * json_loadfd ( int input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\loadfd(input := input_input; flags := input_flags; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:372](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e2b03b8970c9712"></a>
## `json_loads`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const char *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |

```c
json_t * json_loads ( const char * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\loads(input := input_input; flags := input_flags; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:366](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d45d771b27ee3a11"></a>
## `json_null`

### Arguments

No arguments.

```c
json_t * json_null ( void )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\null()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [jansson.h:106](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3554a9c0c990f82"></a>
## `json_number_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const json_t *` | Parameter of the source C declaration. |

```c
double json_number_value ( const json_t * json )
```

number **

**Native result:** `double`.

**Call shape:**

```lm2
document\json\jansson\number_value(json := input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [value.c:963](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L963) · [jansson.h:315](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)


<a id="method-capi_df3b87cba35b0d34"></a>
## `json_object`

### Arguments

No arguments.

```c
json_t * json_object ( void )
```

construction, destruction, reference counting

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\object()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [jansson.h:93](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L93) · [jansson.h:95](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)


<a id="method-capi_200ba5602528a847"></a>
## `json_object_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_clear ( json_t * object )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_clear(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:200](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4da1123788a4be94"></a>
## `json_object_del`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
int json_object_del ( json_t * object , const char * key )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_del(object := input_object; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:198](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9b3ba101d370768"></a>
## `json_object_deln`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `key_len` | `size_t` | Parameter of the source C declaration. |

```c
int json_object_deln ( json_t * object , const char * key , size_t key_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_deln(object := input_object; key := input_key; key_len := input_key_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:199](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_afffdcd3a11c9e43"></a>
## `json_object_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `const json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
json_t * json_object_get ( const json_t * object , const char * key ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\object_get(object := input_object; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:189](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1642e37251124437"></a>
## `json_object_getn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `const json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `key_len` | `size_t` | Parameter of the source C declaration. |

```c
json_t * json_object_getn ( const json_t * object , const char * key , size_t key_len ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\object_getn(object := input_object; key := input_key; key_len := input_key_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:191](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e72b38bd02231c31"></a>
## `json_object_iter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |

```c
void * json_object_iter ( json_t * object )
```

**Native result:** `void *`.

**Call shape:**

```lm2
document\json\jansson\object_iter(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:205](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9f9ed56186d5497"></a>
## `json_object_iter_at`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
void * json_object_iter_at ( json_t * object , const char * key )
```

**Native result:** `void *`.

**Call shape:**

```lm2
document\json\jansson\object_iter_at(object := input_object; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:206](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16bd40e6dde5530b"></a>
## `json_object_iter_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `void *` | Parameter of the source C declaration. |

```c
const char * json_object_iter_key ( void * iter )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\json\jansson\object_iter_key(iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:209](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_194636187f291866"></a>
## `json_object_iter_key_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `void *` | Parameter of the source C declaration. |

```c
size_t json_object_iter_key_len ( void * iter )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\json\jansson\object_iter_key_len(iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:210](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b18e5190b4f150a7"></a>
## `json_object_iter_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `iter` | `void *` | Parameter of the source C declaration. |

```c
void * json_object_iter_next ( json_t * object , void * iter )
```

**Native result:** `void *`.

**Call shape:**

```lm2
document\json\jansson\object_iter_next(object := input_object; iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:208](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc4ba060d23de549"></a>
## `json_object_iter_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `iter` | `void *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_iter_set ( json_t * object , void * iter , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_iter_set(object := input_object; iter := input_iter; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:267](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ad545e32d6ba13e"></a>
## `json_object_iter_set_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `iter` | `void *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_iter_set_new ( json_t * object , void * iter , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_iter_set_new(object := input_object; iter := input_iter; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:212](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0e6b0b13694788d"></a>
## `json_object_iter_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `void *` | Parameter of the source C declaration. |

```c
json_t * json_object_iter_value ( void * iter )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\object_iter_value(iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:211](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df16e3d0369d958f"></a>
## `json_object_key_to_iter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `key` | `const char *` | Parameter of the source C declaration. |

```c
void * json_object_key_to_iter ( const char * key )
```

**Native result:** `void *`.

**Call shape:**

```lm2
document\json\jansson\object_key_to_iter(key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:207](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_907532dff4e6022c"></a>
## `json_object_seed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seed` | `size_t` | Parameter of the source C declaration. |

```c
void json_object_seed ( size_t seed )
```

getters, setters, manipulation

Fall back to a thread-unsafe version

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jansson\object_seed(seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hashtable_seed.c:266](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/hashtable_seed.c#L266) · [jansson.h:185](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L185) · [jansson.h:187](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L187)


<a id="method-capi_6926838d71aa1297"></a>
## `json_object_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_set ( json_t * object , const char * key , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_set(object := input_object; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:248](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1600c98a4ec8a45"></a>
## `json_object_set_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_set_new ( json_t * object , const char * key , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_set_new(object := input_object; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:193](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9fa00a26348d6396"></a>
## `json_object_set_new_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_set_new_nocheck ( json_t * object , const char * key , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_set_new_nocheck(object := input_object; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:195](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db2cdf4417e59ae4"></a>
## `json_object_set_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_set_nocheck ( json_t * object , const char * key , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_set_nocheck(object := input_object; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:257](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_604d5b2e90993f06"></a>
## `json_object_setn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `key_len` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_setn ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_setn(object := input_object; key := input_key; key_len := input_key_len; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:252](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0832371603b01bc9"></a>
## `json_object_setn_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `key_len` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_setn_new ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_setn_new(object := input_object; key := input_key; key_len := input_key_len; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:194](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a445da625e4a061"></a>
## `json_object_setn_new_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `key_len` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_setn_new_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_setn_new_nocheck(object := input_object; key := input_key; key_len := input_key_len; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:196](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed03800cc7758b22"></a>
## `json_object_setn_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `key_len` | `size_t` | Parameter of the source C declaration. |
| `value` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_setn_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_setn_nocheck(object := input_object; key := input_key; key_len := input_key_len; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:262](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a1ab211076e92c9"></a>
## `json_object_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `const json_t *` | Parameter of the source C declaration. |

```c
size_t json_object_size ( const json_t * object )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\json\jansson\object_size(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:188](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8cf319e82df3b81f"></a>
## `json_object_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_update ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_update(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:201](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96450ad155847e8d"></a>
## `json_object_update_existing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_update_existing ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_update_existing(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:202](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d53ae2f80899f516"></a>
## `json_object_update_existing_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_update_existing_new ( json_t * object , json_t * other )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_update_existing_new(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:277](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12b42e93aae5309c"></a>
## `json_object_update_missing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_update_missing ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_update_missing(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:203](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9b786af0ae451a1"></a>
## `json_object_update_missing_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_update_missing_new ( json_t * object , json_t * other )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_update_missing_new(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:283](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_246acb6a7ed3e814"></a>
## `json_object_update_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
static JSON_INLINE int json_object_update_new ( json_t * object , json_t * other )
```

**Native result:** `JSON_INLINE int`.

**Call shape:**

```lm2
document\json\jansson\object_update_new(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:271](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8668468f258e04fe"></a>
## `json_object_update_recursive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `json_t *` | Parameter of the source C declaration. |
| `other` | `json_t *` | Parameter of the source C declaration. |

```c
int json_object_update_recursive ( json_t * object , json_t * other )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\object_update_recursive(object := input_object; other := input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:204](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e79c0d07a7e298e0"></a>
## `json_pack`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
json_t * json_pack ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

pack, unpack

**Native result:** `json_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [jansson.h:324](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L324) · [jansson.h:326](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)


<a id="method-capi_71617a4fd8e6cc18"></a>
## `json_pack_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `error` | `json_error_t *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
json_t * json_pack_ex ( json_error_t * error , size_t flags , const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [jansson.h:327](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4e86c2173006d3f"></a>
## `json_real`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `double` | Parameter of the source C declaration. |

```c
json_t * json_real ( double value )
```

real **

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\real(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [value.c:920](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L920) · [jansson.h:102](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)


<a id="method-capi_9c55e11a69a4709e"></a>
## `json_real_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `real` | `json_t *` | Parameter of the source C declaration. |
| `value` | `double` | Parameter of the source C declaration. |

```c
int json_real_set ( json_t * real , double value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\real_set(real := input_real; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:322](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ddeb70d6e46238df"></a>
## `json_real_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `real` | `const json_t *` | Parameter of the source C declaration. |

```c
double json_real_value ( const json_t * real )
```

**Native result:** `double`.

**Call shape:**

```lm2
document\json\jansson\real_value(real := input_real)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:314](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4c39e7be7f1d60f"></a>
## `json_set_alloc_funcs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `malloc_fn` | `json_malloc_t` | Parameter of the source C declaration. |
| `free_fn` | `json_free_t` | Parameter of the source C declaration. |

```c
void json_set_alloc_funcs ( json_malloc_t malloc_fn , json_free_t free_fn )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jansson\set_alloc_funcs(malloc_fn := input_malloc_fn; free_fn := input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:408](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8d9340d0ff3b406"></a>
## `json_set_alloc_funcs2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `malloc_fn` | `json_malloc_t` | Parameter of the source C declaration. |
| `realloc_fn` | `json_realloc_t` | Parameter of the source C declaration. |
| `free_fn` | `json_free_t` | Parameter of the source C declaration. |

```c
void json_set_alloc_funcs2 ( json_malloc_t malloc_fn , json_realloc_t realloc_fn , json_free_t free_fn )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jansson\set_alloc_funcs2(malloc_fn := input_malloc_fn; realloc_fn := input_realloc_fn; free_fn := input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:411](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f40f7612785b2f6b"></a>
## `json_sprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
json_t * json_sprintf ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 2 ) ) )
```

sprintf

**Native result:** `json_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [jansson.h:340](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L340) · [jansson.h:342](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)


<a id="method-capi_a7e78d2668b00673"></a>
## `json_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `const char *` | Parameter of the source C declaration. |

```c
json_t * json_string ( const char * value )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\string(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:97](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_096d9072c0f40e04"></a>
## `json_string_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `const json_t *` | Parameter of the source C declaration. |

```c
size_t json_string_length ( const json_t * string )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\json\jansson\string_length(string := input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:312](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8731e3f85109456f"></a>
## `json_string_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `const char *` | Parameter of the source C declaration. |

```c
json_t * json_string_nocheck ( const char * value )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\string_nocheck(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:99](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_674aba17385188a5"></a>
## `json_string_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `json_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
int json_string_set ( json_t * string , const char * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\string_set(string := input_string; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:317](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e93ebcd9c60f22c9"></a>
## `json_string_set_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `json_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
int json_string_set_nocheck ( json_t * string , const char * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\string_set_nocheck(string := input_string; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:319](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfce0d50b6d9b57d"></a>
## `json_string_setn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `json_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
int json_string_setn ( json_t * string , const char * value , size_t len )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\string_setn(string := input_string; value := input_value; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:318](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d5ae43ddf530b53"></a>
## `json_string_setn_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `json_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
int json_string_setn_nocheck ( json_t * string , const char * value , size_t len )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\string_setn_nocheck(string := input_string; value := input_value; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:320](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_109b988686584608"></a>
## `json_string_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `const json_t *` | Parameter of the source C declaration. |

```c
const char * json_string_value ( const json_t * string )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\json\jansson\string_value(string := input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:311](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a64763c3bd53caa7"></a>
## `json_stringn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
json_t * json_stringn ( const char * value , size_t len )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\stringn(value := input_value; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:98](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a007480efc1010f"></a>
## `json_stringn_nocheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
json_t * json_stringn_nocheck ( const char * value , size_t len )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\stringn_nocheck(value := input_value; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:100](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6226aa7f87b4e3c0"></a>
## `json_true`

### Arguments

No arguments.

```c
json_t * json_true ( void )
```

simple values **

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\true()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [value.c:974](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L974) · [jansson.h:103](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)


<a id="method-capi_17c5e2a3a6a0f997"></a>
## `json_unpack`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `root` | `json_t *` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int json_unpack ( json_t * root , const char * fmt , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [jansson.h:335](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a3840dc1fb199cd"></a>
## `json_unpack_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `root` | `json_t *` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int json_unpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [jansson.h:336](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f55b97655a34bc95"></a>
## `json_vpack_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `error` | `json_error_t *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
json_t * json_vpack_ex ( json_error_t * error , size_t flags , const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\vpack_ex(error := input_error; flags := input_flags; fmt := input_fmt; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:329](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f75ac2d2c3ad6b4"></a>
## `json_vsprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
json_t * json_vsprintf ( const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 0 ) ) )
```

**Native result:** `json_t *`.

**Call shape:**

```lm2
document\json\jansson\vsprintf(fmt := input_fmt; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:344](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f16ad575d7351f6"></a>
## `json_vunpack_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `root` | `json_t *` | Parameter of the source C declaration. |
| `error` | `json_error_t *` | Parameter of the source C declaration. |
| `flags` | `size_t` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
int json_vunpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , va_list ap )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jansson\vunpack_ex(root := input_root; error := input_error; flags := input_flags; fmt := input_fmt; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jansson.h:337](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
