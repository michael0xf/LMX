# databases:hiredis — method reference

Pinned source version: `v1.5.1`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_cafc2c3b84540eff"></a>
## `c99_snprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `char *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45d67b73f59a1b65"></a>
## `c99_vsnprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `char *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\c99_vsnprintf(str := input_str; size := input_size; format := input_format; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c985de3d60a1217"></a>
## `dictAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ht` | `dict *` | Parameter of the source C declaration. |
| `key` | `void *` | Parameter of the source C declaration. |
| `val` | `void *` | Parameter of the source C declaration. |

```c
static int dictAdd ( dict * ht , void * key , void * val )
```

Add an element to the target hash table

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\dictAdd(ht := input_ht; key := input_key; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117)


<a id="method-capi_b88b58751d0c0b8d"></a>
## `dictCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `type` | `dictType *` | Parameter of the source C declaration. |
| `privDataPtr` | `void *` | Parameter of the source C declaration. |

```c
static dict * dictCreate ( dictType * type , void * privDataPtr )
```

Create a new hash table

**Native result:** `dict *`.

**Call shape:**

```lm2
db\redis\hiredis\dictCreate(type := input_type; privDataPtr := input_privDataPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115)


<a id="method-capi_84f36d21d82a24e4"></a>
## `dictDelete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ht` | `dict *` | Parameter of the source C declaration. |
| `key` | `const void *` | Parameter of the source C declaration. |

```c
static int dictDelete ( dict * ht , const void * key )
```

Search and remove an element

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\dictDelete(ht := input_ht; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119)


<a id="method-capi_eab6179b517c14eb"></a>
## `dictExpand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ht` | `dict *` | Parameter of the source C declaration. |
| `size` | `unsigned long` | Parameter of the source C declaration. |

```c
static int dictExpand ( dict * ht , unsigned long size )
```

Expand or create the hashtable

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\dictExpand(ht := input_ht; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116)


<a id="method-capi_44143ce98ef4e967"></a>
## `dictFind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ht` | `dict *` | Parameter of the source C declaration. |
| `key` | `const void *` | Parameter of the source C declaration. |

```c
static dictEntry * dictFind ( dict * ht , const void * key )
```

**Native result:** `dictEntry *`.

**Call shape:**

```lm2
db\redis\hiredis\dictFind(ht := input_ht; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b61fc4bffd70b419"></a>
## `dictGenHashFunction`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `const unsigned char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )
```

API

Generic hash function (a popular one from Bernstein).
I tested a few and this was the best.

**Native result:** `unsigned int`.

**Call shape:**

```lm2
db\redis\hiredis\dictGenHashFunction(buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113) · [dict.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L114)


<a id="method-capi_8674c7657b82480d"></a>
## `dictInitIterator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `dictIterator *` | Parameter of the source C declaration. |
| `ht` | `dict *` | Parameter of the source C declaration. |

```c
static void dictInitIterator ( dictIterator * iter , dict * ht )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\dictInitIterator(iter := input_iter; ht := input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1222f651ba47fe69"></a>
## `dictNext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `dictIterator *` | Parameter of the source C declaration. |

```c
static dictEntry * dictNext ( dictIterator * iter )
```

**Native result:** `dictEntry *`.

**Call shape:**

```lm2
db\redis\hiredis\dictNext(iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eec8535436eb8863"></a>
## `dictRelease`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ht` | `dict *` | Parameter of the source C declaration. |

```c
static void dictRelease ( dict * ht )
```

Clear & Release the hash table

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\dictRelease(ht := input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120)


<a id="method-capi_e0afef6809a7fa0e"></a>
## `dictReplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ht` | `dict *` | Parameter of the source C declaration. |
| `key` | `void *` | Parameter of the source C declaration. |
| `val` | `void *` | Parameter of the source C declaration. |

```c
static int dictReplace ( dict * ht , void * key , void * val )
```

Add an element, discarding the old if the key already exists. Return 1 if the key was added from scratch, 0 if there was already an element with such key and dictReplace() just performed a value update operation.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\dictReplace(ht := input_ht; key := input_key; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118)


<a id="method-capi_c20f64d947d812e6"></a>
## `ffc_from_chars_double`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `start` | `const char *` | Parameter of the source C declaration. |
| `end` | `const char *` | Parameter of the source C declaration. |
| `out` | `double *` | Parameter of the source C declaration. |

```c
ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )
```

When included from a FFC_IMPL translation unit, the critical-path API functions are declared always_inline so GCC inlines them at call sites in the same TU. In non-FFC_IMPL TUs the declarations are plain extern.

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_from_chars_double(start := input_start; end := input_end; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254)


<a id="method-capi_9f6bb8556ee14c00"></a>
## `ffc_from_chars_double_options`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `start` | `const char *` | Parameter of the source C declaration. |
| `end` | `const char *` | Parameter of the source C declaration. |
| `out` | `double *` | Parameter of the source C declaration. |
| `options` | `ffc_parse_options` | Parameter of the source C declaration. |

```c
ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_from_chars_double_options(start := input_start; end := input_end; out := input_out; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84adb41ef766db8e"></a>
## `ffc_from_chars_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `start` | `const char *` | Parameter of the source C declaration. |
| `end` | `const char *` | Parameter of the source C declaration. |
| `out` | `float *` | Parameter of the source C declaration. |

```c
ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_from_chars_float(start := input_start; end := input_end; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f85d584416170f96"></a>
## `ffc_from_chars_float_options`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `start` | `const char *` | Parameter of the source C declaration. |
| `end` | `const char *` | Parameter of the source C declaration. |
| `out` | `float *` | Parameter of the source C declaration. |
| `options` | `ffc_parse_options` | Parameter of the source C declaration. |

```c
ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_from_chars_float_options(start := input_start; end := input_end; out := input_out; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40b401407505a808"></a>
## `ffc_parse_double`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `out` | `double *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_double ( size_t len , const char * input , double * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_double(len := input_len; input := input_input; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d9bc786dd3ccf3f"></a>
## `ffc_parse_double_simple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `outcome` | `ffc_outcome *` | Parameter of the source C declaration. |

```c
double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )
```

A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

**Native result:** `double`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_double_simple(len := input_len; input := input_input; outcome := input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210)


<a id="method-capi_1f91e9b907ca0bc7"></a>
## `ffc_parse_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `out` | `float *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_float ( size_t len , const char * s , float * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_float(len := input_len; s := input_s; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51d67e7a15bf968f"></a>
## `ffc_parse_float_simple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `outcome` | `ffc_outcome *` | Parameter of the source C declaration. |

```c
float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )
```

A simplified API; the result will be 0.0 on error, not uninitialized. If outcome is null, it will not be written to

**Native result:** `float`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_float_simple(len := input_len; s := input_s; outcome := input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261)


<a id="method-capi_c414a583cbf0fbd3"></a>
## `ffc_parse_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `out` | `int32_t *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_i32(len := input_len; input := input_input; base := input_base; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_486ca6eb613bbb8b"></a>
## `ffc_parse_i32_simple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `outcome` | `ffc_outcome *` | Parameter of the source C declaration. |

```c
int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_i32_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44a0be4da138442c"></a>
## `ffc_parse_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `out` | `int64_t *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_i64(len := input_len; input := input_input; base := input_base; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_155d64650e0de4f0"></a>
## `ffc_parse_i64_simple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `outcome` | `ffc_outcome *` | Parameter of the source C declaration. |

```c
int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

A simplified API; the result will be 0 on error, not uninitialized. If outcome is null, it will not be written to

**Native result:** `int64_t`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_i64_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275)


<a id="method-capi_2ad69eaf16e0f6e6"></a>
## `ffc_parse_json_number`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `start` | `const char *` | Parameter of the source C declaration. |
| `end` | `const char *` | Parameter of the source C declaration. |
| `out` | `ffc_json_number *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_json_number(start := input_start; end := input_end; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47c6178c8c2bca40"></a>
## `ffc_parse_options_default`

### Arguments

No arguments.

```c
ffc_parse_options ffc_parse_options_default ( void )
```

section: parse

**Native result:** `ffc_parse_options`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_options_default()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)


<a id="method-capi_d416b928c9cdea1d"></a>
## `ffc_parse_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `out` | `uint32_t *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_u32(len := input_len; input := input_input; base := input_base; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_184dd47bcb413711"></a>
## `ffc_parse_u32_simple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `outcome` | `ffc_outcome *` | Parameter of the source C declaration. |

```c
uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_u32_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_014edf9043f2ce65"></a>
## `ffc_parse_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `out` | `uint64_t *` | Parameter of the source C declaration. |

```c
ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )
```

**Native result:** `ffc_result`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_u64(len := input_len; input := input_input; base := input_base; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88b5858c0731f8fc"></a>
## `ffc_parse_u64_simple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `size_t` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `outcome` | `ffc_outcome *` | Parameter of the source C declaration. |

```c
uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
db\redis\hiredis\ffc_parse_u64_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_488d49dfcff1691e"></a>
## `freeRedisRunLoop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `redisRunLoop` | `RedisRunLoop *` | Parameter of the source C declaration. |

```c
static int freeRedisRunLoop ( RedisRunLoop * redisRunLoop )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\freeRedisRunLoop(redisRunLoop := input_redisRunLoop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_622ed1acc07f52ac"></a>
## `freeReplyObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `reply` | `void *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\freeReplyObject(reply := input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136) · [hiredis.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L47)


<a id="method-capi_bdfd54abc10f2e40"></a>
## `hi_calloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nmemb` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * hi_calloc ( size_t nmemb , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
db\redis\hiredis\hi_calloc(nmemb := input_nmemb; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7b9f5be111eda8f"></a>
## `hi_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
void hi_free ( void * ptr )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\hi_free(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db3d2228f8aae427"></a>
## `hi_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * hi_malloc ( size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
db\redis\hiredis\hi_malloc(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ee611f80c09ef31"></a>
## `hi_realloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * hi_realloc ( void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
db\redis\hiredis\hi_realloc(ptr := input_ptr; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_561f2934b320712c"></a>
## `hi_strdup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |

```c
char * hi_strdup ( const char * str )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\redis\hiredis\hi_strdup(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f2e7f93f9abcdca"></a>
## `hiredisResetAllocators`

### Arguments

No arguments.

```c
void hiredisResetAllocators ( void )
```

Reset allocators to use libc defaults

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\hiredisResetAllocators()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)


<a id="method-capi_1deb0c51eaec7ca4"></a>
## `hiredisSetAllocators`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ha` | `hiredisAllocFuncs *` | Parameter of the source C declaration. |

```c
hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )
```

Override hiredis' allocators with ones supplied by the user

**Native result:** `hiredisAllocFuncs`.

**Call shape:**

```lm2
db\redis\hiredis\hiredisSetAllocators(ha := input_ha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50)


<a id="method-capi_7fd1700a46455e14"></a>
## `on_handle_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `uv_handle_t *` | Parameter of the source C declaration. |

```c
static void on_handle_close ( uv_handle_t * handle )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\on_handle_close(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e0726c60d4af8a88"></a>
## `on_timer_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `uv_handle_t *` | Parameter of the source C declaration. |

```c
static void on_timer_close ( uv_handle_t * handle )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\on_timer_close(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7662d148aeb4ac9f"></a>
## `redisAeAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisAeAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a729ce022c8e7f65"></a>
## `redisAeAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisAeAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52bd84af92e0f68e"></a>
## `redisAeAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `loop` | `aeEventLoop *` | Parameter of the source C declaration. |
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
static int redisAeAttach ( aeEventLoop * loop , redisAsyncContext * ac )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeAttach(loop := input_loop; ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_061c000d7963d72d"></a>
## `redisAeCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisAeCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ab61925b09a6219d"></a>
## `redisAeDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisAeDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bae0f1fffd9ea52f"></a>
## `redisAeDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisAeDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7475fa512fa446ec"></a>
## `redisAeReadEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `el` | `aeEventLoop *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `mask` | `int` | Parameter of the source C declaration. |

```c
static void redisAeReadEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeReadEvent(el := input_el; fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5638c67dfc8c135e"></a>
## `redisAeWriteEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `el` | `aeEventLoop *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `mask` | `int` | Parameter of the source C declaration. |

```c
static void redisAeWriteEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAeWriteEvent(el := input_el; fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17e4234e0279bd7a"></a>
## `redisAppendCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int redisAppendCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_61a4b4b1d14d8b7a"></a>
## `redisAppendCommandArgv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `argv` | `const char * *` | Parameter of the source C declaration. |
| `argvlen` | `const size_t *` | Parameter of the source C declaration. |

```c
int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAppendCommandArgv(c := input_c; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22ad5640fbe781bb"></a>
## `redisAppendFormattedCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `cmd` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )
```

Write a formatted command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAppendFormattedCommand(c := input_c; cmd := input_cmd; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)


<a id="method-capi_0b1ee0ce1c286c18"></a>
## `redisAsyncCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisCallbackFn *` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int redisAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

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

Source: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a431c12dac94a1fb"></a>
## `redisAsyncCommandArgv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisCallbackFn *` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `argv` | `const char * *` | Parameter of the source C declaration. |
| `argvlen` | `const size_t *` | Parameter of the source C declaration. |

```c
int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncCommandArgv(ac := input_ac; fn := input_fn; privdata := input_privdata; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c4e7861afb94ae4"></a>
## `redisAsyncConnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncConnect(ip := input_ip; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83edad76e9bec3a1"></a>
## `redisAsyncConnectBind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `source_addr` | `const char *` | Parameter of the source C declaration. |

```c
redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncConnectBind(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09de4a221fa36d19"></a>
## `redisAsyncConnectBindWithReuse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `source_addr` | `const char *` | Parameter of the source C declaration. |

```c
redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncConnectBindWithReuse(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ecfffa584a16868"></a>
## `redisAsyncConnectUnix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |

```c
redisAsyncContext * redisAsyncConnectUnix ( const char * path )
```

**Native result:** `redisAsyncContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncConnectUnix(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6ec48896532c5ceb"></a>
## `redisAsyncConnectWithOptions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const redisOptions *` | Parameter of the source C declaration. |

```c
redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )
```

Functions that proxy to hiredis

**Native result:** `redisAsyncContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncConnectWithOptions(options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)


<a id="method-capi_58e2fd3c29629174"></a>
## `redisAsyncDisconnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncDisconnect(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131) · [example-poll.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L19)


<a id="method-capi_ebf5fb4dd47db3ec"></a>
## `redisAsyncFormattedCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisCallbackFn *` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `cmd` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncFormattedCommand(ac := input_ac; fn := input_fn; privdata := input_privdata; cmd := input_cmd; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90ab66d82a8938c0"></a>
## `redisAsyncFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
void redisAsyncFree ( redisAsyncContext * ac )
```

Free the async context. When this function is called from a callback, control needs to be returned to redisProcessCallbacks() before actual free'ing. To do so, a flag is set on the context which is picked up by redisProcessCallbacks(). Otherwise, the context is immediately free'd.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncFree(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)


<a id="method-capi_3ec6cf1138b5bda5"></a>
## `redisAsyncHandleRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
void redisAsyncHandleRead ( redisAsyncContext * ac )
```

Handle read/write events

This function should be called when the socket is readable.
It processes all replies that can be read and executes their callbacks.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncHandleRead(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134) · [async.h:135](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)


<a id="method-capi_4c8f658626d0a607"></a>
## `redisAsyncHandleTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
void redisAsyncHandleTimeout ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncHandleTimeout(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0b3b4254736f724"></a>
## `redisAsyncHandleWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
void redisAsyncHandleWrite ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncHandleWrite(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e069a9fa84543ce1"></a>
## `redisAsyncRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
void redisAsyncRead ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncRead(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef18b315062a682b"></a>
## `redisAsyncSetConnectCallback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisConnectCallback *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallback(ac := input_ac; fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd0ed4396cfc86f6"></a>
## `redisAsyncSetConnectCallbackNC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisConnectCallbackNC *` | Parameter of the source C declaration. |

```c
int redisAsyncSetConnectCallbackNC ( redisAsyncContext * ac , redisConnectCallbackNC * fn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallbackNC(ac := input_ac; fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06aaf1ab1be2401e"></a>
## `redisAsyncSetDisconnectCallback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisDisconnectCallback *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncSetDisconnectCallback(ac := input_ac; fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a64d0373cb5c13d2"></a>
## `redisAsyncSetPushCallback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisAsyncPushFn *` | Parameter of the source C declaration. |

```c
redisAsyncPushFn * redisAsyncSetPushCallback ( redisAsyncContext * ac , redisAsyncPushFn * fn )
```

**Native result:** `redisAsyncPushFn *`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncSetPushCallback(ac := input_ac; fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e09b5ef036246fd"></a>
## `redisAsyncSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
int redisAsyncSetTimeout ( redisAsyncContext * ac , struct timeval tv )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncSetTimeout(ac := input_ac; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a69c5aa3d3c638dc"></a>
## `redisAsyncWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
void redisAsyncWrite ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisAsyncWrite(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0105c75108213bcd"></a>
## `redisBufferRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
int redisBufferRead ( redisContext * c )
```

Use this function to handle a read event on the descriptor. It will try and read some bytes from the socket and feed them to the reply parser.

After this function is called, you may use redisGetReplyFromReader to
see if there is a reply available.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisBufferRead(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)


<a id="method-capi_a52bcefafbc2c14e"></a>
## `redisBufferWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `done` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisBufferWrite(c := input_c; done := input_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)


<a id="method-capi_5f8b85a8c33b2c87"></a>
## `redisCheckConnectDone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `completed` | `int *` | Parameter of the source C declaration. |

```c
int redisCheckConnectDone ( redisContext * c , int * completed )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisCheckConnectDone(c := input_c; completed := input_completed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_559ad4b4f88b4b10"></a>
## `redisCheckSocketError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
int redisCheckSocketError ( redisContext * c )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisCheckSocketError(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_180454d543fad9c2"></a>
## `redisCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
void * redisCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `void *`.

**Call form:** variadic arguments require a finite typed specialization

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

Source: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b917bba49abc7171"></a>
## `redisCommandArgv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `argv` | `const char * *` | Parameter of the source C declaration. |
| `argvlen` | `const size_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisCommandArgv(c := input_c; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f369f836396b201"></a>
## `redisConnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |

```c
redisContext * redisConnect ( const char * ip , int port )
```

Connect to a Redis instance. On error the field error in the returned context will be set to the return value of the error function. When no set of reply functions is given, the default set will be used.

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnect(ip := input_ip; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)


<a id="method-capi_8056b9b91dddc767"></a>
## `redisConnectBindNonBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `source_addr` | `const char *` | Parameter of the source C declaration. |

```c
redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnectBindNonBlock(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99d77ffa2485b14b"></a>
## `redisConnectBindNonBlockWithReuse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `source_addr` | `const char *` | Parameter of the source C declaration. |

```c
redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnectBindNonBlockWithReuse(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94582831454d18d9"></a>
## `redisConnectFd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `redisFD` | Parameter of the source C declaration. |

```c
redisContext * redisConnectFd ( redisFD fd )
```

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnectFd(fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2df90ea392573b13"></a>
## `redisConnectNonBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |

```c
redisContext * redisConnectNonBlock ( const char * ip , int port )
```

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnectNonBlock(ip := input_ip; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7eb0d7c9a7b51076"></a>
## `redisConnectUnix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |

```c
redisContext * redisConnectUnix ( const char * path )
```

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnectUnix(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9e08f133778f5b47"></a>
## `redisConnectUnixNonBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |

```c
redisContext * redisConnectUnixNonBlock ( const char * path )
```

**Native result:** `redisContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisConnectUnixNonBlock(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b8a2746a2ea4b2f"></a>
## `redisConnectUnixWithTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `tv` | `const struct timeval` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisConnectUnixWithTimeout(path := input_path; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56cc03626d7bd5c0"></a>
## `redisConnectWithOptions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `const redisOptions *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisConnectWithOptions(options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13bae3d6d987b06a"></a>
## `redisConnectWithTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `tv` | `const struct timeval` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisConnectWithTimeout(ip := input_ip; port := input_port; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d3ce92b3f6ff183"></a>
## `redisContextConnectBindTcp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `addr` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `timeout` | `const struct timeval *` | Parameter of the source C declaration. |
| `source_addr` | `const char *` | Parameter of the source C declaration. |

```c
int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisContextConnectBindTcp(c := input_c; addr := input_addr; port := input_port; timeout := input_timeout; source_addr := input_source_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_755dc136337c847d"></a>
## `redisContextConnectTcp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `addr` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `timeout` | `const struct timeval *` | Parameter of the source C declaration. |

```c
int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisContextConnectTcp(c := input_c; addr := input_addr; port := input_port; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c80eaa03ef3b2bda"></a>
## `redisContextConnectUnix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `timeout` | `const struct timeval *` | Parameter of the source C declaration. |

```c
int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisContextConnectUnix(c := input_c; path := input_path; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9af3248c2275f09"></a>
## `redisContextSetTcpUserTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `timeout` | `unsigned int` | Parameter of the source C declaration. |

```c
int redisContextSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisContextSetTcpUserTimeout(c := input_c; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08d3713f7c867bd6"></a>
## `redisContextSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `tv` | `const struct timeval` | Parameter of the source C declaration. |

```c
int redisContextSetTimeout ( redisContext * c , const struct timeval tv )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisContextSetTimeout(c := input_c; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_128bca8e69906960"></a>
## `redisCreateSSLContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cacert_filename` | `const char *` | Parameter of the source C declaration. |
| `capath` | `const char *` | Parameter of the source C declaration. |
| `cert_filename` | `const char *` | Parameter of the source C declaration. |
| `private_key_filename` | `const char *` | Parameter of the source C declaration. |
| `server_name` | `const char *` | Parameter of the source C declaration. |
| `error` | `redisSSLContextError *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisCreateSSLContext(cacert_filename := input_cacert_filename; capath := input_capath; cert_filename := input_cert_filename; private_key_filename := input_private_key_filename; server_name := input_server_name; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117) · [hiredis_ssl.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L140)


<a id="method-capi_45a93c32c3d73347"></a>
## `redisCreateSSLContextWithOptions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `options` | `redisSSLOptions *` | Parameter of the source C declaration. |
| `error` | `redisSSLContextError *` | Parameter of the source C declaration. |

```c
redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )
```

Helper function to initialize an OpenSSL context that can be used to initiate SSL connections. This is a more extensible version of redisCreateSSLContext().

options contains a structure of SSL options to use.

If error is non-null, it will be populated in case the context creation fails
(returning a NULL).

**Native result:** `redisSSLContext *`.

**Call shape:**

```lm2
db\redis\hiredis\redisCreateSSLContextWithOptions(options := input_options; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153)


<a id="method-capi_955be16b68d646f4"></a>
## `redisEnableKeepAlive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
int redisEnableKeepAlive ( redisContext * c )
```

Enable connection KeepAlive.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisEnableKeepAlive(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)


<a id="method-capi_7f76854790dd2ded"></a>
## `redisEnableKeepAliveWithInterval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `interval` | `int` | Parameter of the source C declaration. |

```c
int redisEnableKeepAliveWithInterval ( redisContext * c , int interval )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisEnableKeepAliveWithInterval(c := input_c; interval := input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d3cb82f2fc80432"></a>
## `redisFormatCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `target` | `char * *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int redisFormatCommand ( char * * target , const char * format , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b605fa0d5546549d"></a>
## `redisFormatCommandArgv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `target` | `char * *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `argv` | `const char * *` | Parameter of the source C declaration. |
| `argvlen` | `const size_t *` | Parameter of the source C declaration. |

```c
long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )
```

Format a command according to the Redis protocol. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

**Native result:** `long long`.

**Call shape:**

```lm2
db\redis\hiredis\redisFormatCommandArgv(target := input_target; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)


<a id="method-capi_4a84191e1a0e863d"></a>
## `redisFormatSdsCommandArgv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `target` | `sds *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `argv` | `const char * *` | Parameter of the source C declaration. |
| `argvlen` | `const size_t *` | Parameter of the source C declaration. |

```c
long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )
```

Format a command according to the Redis protocol using an sds string and sdscatfmt for the processing of arguments. This function takes the number of arguments, an array with arguments and an array with their lengths. If the latter is set to NULL, strlen will be used to compute the argument lengths.

**Native result:** `long long`.

**Call shape:**

```lm2
db\redis\hiredis\redisFormatSdsCommandArgv(target := input_target; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)


<a id="method-capi_14aab942ef923835"></a>
## `redisFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisFree(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f2e9b9f58f0ccdd"></a>
## `redisFreeCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cmd` | `char *` | Parameter of the source C declaration. |

```c
void redisFreeCommand ( char * cmd )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisFreeCommand(cmd := input_cmd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5f503659de112ca"></a>
## `redisFreeKeepFd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
redisFD redisFreeKeepFd ( redisContext * c )
```

**Native result:** `redisFD`.

**Call shape:**

```lm2
db\redis\hiredis\redisFreeKeepFd(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fbc98851836ec6dd"></a>
## `redisFreeSSLContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `redis_ssl_ctx` | `redisSSLContext *` | Parameter of the source C declaration. |

```c
void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )
```

Free a previously created OpenSSL context.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisFreeSSLContext(redis_ssl_ctx := input_redis_ssl_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159)


<a id="method-capi_4b805eb7ae50ca2a"></a>
## `redisFreeSdsCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cmd` | `sds` | Parameter of the source C declaration. |

```c
void redisFreeSdsCommand ( sds cmd )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisFreeSdsCommand(cmd := input_cmd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7ac7d2f306ce3e6"></a>
## `redisGetReply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `reply` | `void * *` | Parameter of the source C declaration. |

```c
int redisGetReply ( redisContext * c , void * * reply )
```

In a blocking context, this function first checks if there are unconsumed replies to return and returns one if so. Otherwise, it flushes the output buffer to the socket and reads until it has a reply. In a non-blocking context, it will return unconsumed replies until there are no more.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisGetReply(c := input_c; reply := input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)


<a id="method-capi_fa0c23fefdb1d5e7"></a>
## `redisGetReplyFromReader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `reply` | `void * *` | Parameter of the source C declaration. |

```c
int redisGetReplyFromReader ( redisContext * c , void * * reply )
```

Get a reply from our reader or set an error in the context.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisGetReplyFromReader(c := input_c; reply := input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)


<a id="method-capi_5b6ff81e5e32a64c"></a>
## `redisInitOpenSSL`

### Arguments

No arguments.

```c
int redisInitOpenSSL ( void )
```

Helper function to initialize the OpenSSL library.

OpenSSL requires one-time initialization before it can be used. Callers should
call this function only once, and only if OpenSSL is not directly initialized
elsewhere.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisInitOpenSSL()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)


<a id="method-capi_881242c51dc4465a"></a>
## `redisInitiateSSL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `ssl` | `struct ssl_st *` | Parameter of the source C declaration. |

```c
int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )
```

Initiate SSL/TLS negotiation on a provided OpenSSL SSL object.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisInitiateSSL(c := input_c; ssl := input_ssl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175)


<a id="method-capi_bbf6dab8cef20c5c"></a>
## `redisInitiateSSLWithContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `redis_ssl_ctx` | `redisSSLContext *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisInitiateSSLWithContext(c := input_c; redis_ssl_ctx := input_redis_ssl_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161) · [hiredis_ssl.h:169](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L169)


<a id="method-capi_6d2b8c8fc8f22c10"></a>
## `redisIvykisAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5344a5e34dddbe7a"></a>
## `redisIvykisAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_803804b828958406"></a>
## `redisIvykisAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
static int redisIvykisAttach ( redisAsyncContext * ac )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisAttach(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad04ea2705820db9"></a>
## `redisIvykisCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f15ba7c54ba3f3dd"></a>
## `redisIvykisDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a420727fbda1435"></a>
## `redisIvykisDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc3a8b21b9b1293c"></a>
## `redisIvykisReadEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisReadEvent ( void * arg )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisReadEvent(arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_930d0977ca12c002"></a>
## `redisIvykisWriteEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg` | `void *` | Parameter of the source C declaration. |

```c
static void redisIvykisWriteEvent ( void * arg )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisIvykisWriteEvent(arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a890f2e8ae171a5"></a>
## `redisKeepAlive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `interval` | `int` | Parameter of the source C declaration. |

```c
int redisKeepAlive ( redisContext * c , int interval )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisKeepAlive(c := input_c; interval := input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02a4049c28ffb981"></a>
## `redisLibevAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibevAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f5f29223203528c"></a>
## `redisLibevAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibevAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d697c81ed25abb1d"></a>
## `redisLibevAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `EV_P_ redisAsyncContext *` | Parameter of the source C declaration. |

```c
static int redisLibevAttach ( EV_P_ redisAsyncContext * ac )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevAttach(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d87d56092f09fcd"></a>
## `redisLibevCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibevCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc3a4bc04700f739"></a>
## `redisLibevDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibevDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa768db5a9553699"></a>
## `redisLibevDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibevDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8556d3d5c1bc4691"></a>
## `redisLibevReadEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `watcher` | `EV_P_ ev_io *` | Parameter of the source C declaration. |
| `revents` | `int` | Parameter of the source C declaration. |

```c
static void redisLibevReadEvent ( EV_P_ ev_io * watcher , int revents )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevReadEvent(watcher := input_watcher; revents := input_revents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54cea881b9a358c0"></a>
## `redisLibevSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static void redisLibevSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevSetTimeout(privdata := input_privdata; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7e12583337ca943"></a>
## `redisLibevStopTimer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibevStopTimer ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevStopTimer(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3e309904b2c4613"></a>
## `redisLibevTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timer` | `EV_P_ ev_timer *` | Parameter of the source C declaration. |
| `revents` | `int` | Parameter of the source C declaration. |

```c
static void redisLibevTimeout ( EV_P_ ev_timer * timer , int revents )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevTimeout(timer := input_timer; revents := input_revents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd6cf4616ddb9db4"></a>
## `redisLibevWriteEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `watcher` | `EV_P_ ev_io *` | Parameter of the source C declaration. |
| `revents` | `int` | Parameter of the source C declaration. |

```c
static void redisLibevWriteEvent ( EV_P_ ev_io * watcher , int revents )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibevWriteEvent(watcher := input_watcher; revents := input_revents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c09ff19cea7bfc0"></a>
## `redisLibeventAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibeventAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af62d21f7f06c418"></a>
## `redisLibeventAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibeventAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6e4e6e5477893e9"></a>
## `redisLibeventAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `base` | `struct event_base *` | Parameter of the source C declaration. |

```c
static int redisLibeventAttach ( redisAsyncContext * ac , struct event_base * base )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventAttach(ac := input_ac; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c42ca7051f0207bf"></a>
## `redisLibeventCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibeventCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfd091d35727bf0c"></a>
## `redisLibeventDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibeventDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_acc6f5d049aaac6a"></a>
## `redisLibeventDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibeventDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ee98ea449cf96e8"></a>
## `redisLibeventDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `redisLibeventEvents *` | Parameter of the source C declaration. |

```c
static void redisLibeventDestroy ( redisLibeventEvents * e )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventDestroy(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6831c51d87ce20ec"></a>
## `redisLibeventHandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `evutil_socket_t` | Parameter of the source C declaration. |
| `event` | `short` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibeventHandler ( evutil_socket_t fd , short event , void * arg )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventHandler(fd := input_fd; event := input_event; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11c24d239d2f500f"></a>
## `redisLibeventSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static void redisLibeventSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventSetTimeout(privdata := input_privdata; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5c3504e33072eee"></a>
## `redisLibeventUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |
| `flag` | `short` | Parameter of the source C declaration. |
| `isRemove` | `int` | Parameter of the source C declaration. |

```c
static void redisLibeventUpdate ( void * privdata , short flag , int isRemove )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibeventUpdate(privdata := input_privdata; flag := input_flag; isRemove := input_isRemove)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0fa11ede812434e4"></a>
## `redisLibhvAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibhvAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6964d195f2d3ff73"></a>
## `redisLibhvAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibhvAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_512c7fb10db7b3e9"></a>
## `redisLibhvAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `loop` | `hloop_t *` | Parameter of the source C declaration. |

```c
static int redisLibhvAttach ( redisAsyncContext * ac , hloop_t * loop )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvAttach(ac := input_ac; loop := input_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_182d170259738625"></a>
## `redisLibhvCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibhvCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7422f34038b6941d"></a>
## `redisLibhvDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibhvDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a83fa4edba7662e2"></a>
## `redisLibhvDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibhvDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a68bcc66ed08af3e"></a>
## `redisLibhvHandleEvents`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `io` | `hio_t *` | Parameter of the source C declaration. |

```c
static void redisLibhvHandleEvents ( hio_t * io )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvHandleEvents(io := input_io)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_078c112a5b96652b"></a>
## `redisLibhvSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static void redisLibhvSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvSetTimeout(privdata := input_privdata; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f74289522acbe4c3"></a>
## `redisLibhvTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timer` | `htimer_t *` | Parameter of the source C declaration. |

```c
static void redisLibhvTimeout ( htimer_t * timer )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibhvTimeout(timer := input_timer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39983d8dd78b434c"></a>
## `redisLibsdeventAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibsdeventAddRead ( void * userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventAddRead(userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_757142c2eface892"></a>
## `redisLibsdeventAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibsdeventAddWrite ( void * userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventAddWrite(userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0213ccb5fa33199a"></a>
## `redisLibsdeventAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `event` | `struct sd_event *` | Parameter of the source C declaration. |

```c
static int redisLibsdeventAttach ( redisAsyncContext * ac , struct sd_event * event )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventAttach(ac := input_ac; event := input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7ce0a505eccb1aa"></a>
## `redisLibsdeventCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibsdeventCleanup ( void * userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventCleanup(userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc13878078c43c12"></a>
## `redisLibsdeventDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibsdeventDelRead ( void * userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventDelRead(userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf028fa7dbefae66"></a>
## `redisLibsdeventDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibsdeventDelWrite ( void * userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventDelWrite(userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3eee01950962774b"></a>
## `redisLibsdeventDestroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `redisLibsdeventEvents *` | Parameter of the source C declaration. |

```c
static void redisLibsdeventDestroy ( redisLibsdeventEvents * e )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventDestroy(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47223b057b754518"></a>
## `redisLibsdeventHandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sd_event_source *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `event` | `uint32_t` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static int redisLibsdeventHandler ( sd_event_source * s , int fd , uint32_t event , void * userdata )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventHandler(s := input_s; fd := input_fd; event := input_event; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ed609415ae2b81f"></a>
## `redisLibsdeventSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `userdata` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static void redisLibsdeventSetTimeout ( void * userdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventSetTimeout(userdata := input_userdata; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02bca6d5c05d6513"></a>
## `redisLibsdeventTimeoutHandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sd_event_source *` | Parameter of the source C declaration. |
| `usec` | `uint64_t` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
static int redisLibsdeventTimeoutHandler ( sd_event_source * s , uint64_t usec , void * userdata )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibsdeventTimeoutHandler(s := input_s; usec := input_usec; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11147d9c163b7a08"></a>
## `redisLibuvAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibuvAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ee686d3535eca00"></a>
## `redisLibuvAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibuvAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0903a6bfd11a53df"></a>
## `redisLibuvAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `loop` | `uv_loop_t *` | Parameter of the source C declaration. |

```c
static int redisLibuvAttach ( redisAsyncContext * ac , uv_loop_t * loop )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvAttach(ac := input_ac; loop := input_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_876b7bc4111d9397"></a>
## `redisLibuvCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibuvCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19d5e8b55e0611ec"></a>
## `redisLibuvDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibuvDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc56578a3e0ac071"></a>
## `redisLibuvDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisLibuvDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_afd9b90c2c11f934"></a>
## `redisLibuvPoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `uv_poll_t *` | Parameter of the source C declaration. |
| `status` | `int` | Parameter of the source C declaration. |
| `events` | `int` | Parameter of the source C declaration. |

```c
static void redisLibuvPoll ( uv_poll_t * handle , int status , int events )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvPoll(handle := input_handle; status := input_status; events := input_events)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2525806e8b941f68"></a>
## `redisLibuvSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static void redisLibuvSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvSetTimeout(privdata := input_privdata; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51f37cf36ff3fa1f"></a>
## `redisLibuvTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timer` | `uv_timer_t *` | Parameter of the source C declaration. |
| `status` | `int` | Parameter of the source C declaration. |

```c
static void redisLibuvTimeout ( uv_timer_t * timer , int status )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisLibuvTimeout(timer := input_timer; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93e33681b3af9750"></a>
## `redisMacOSAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisMacOSAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2695bb2b37d2fcd6"></a>
## `redisMacOSAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisMacOSAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba029d60e4b996f1"></a>
## `redisMacOSAsyncCallback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `CFSocketRef __unused` | Parameter of the source C declaration. |
| `callbackType` | `CFSocketCallBackType` | Parameter of the source C declaration. |
| `address` | `CFDataRef __unused` | Parameter of the source C declaration. |
| `data` | `const void __unused *` | Parameter of the source C declaration. |
| `info` | `void *` | Parameter of the source C declaration. |

```c
static void redisMacOSAsyncCallback ( CFSocketRef __unused s , CFSocketCallBackType callbackType , CFDataRef __unused address , const void __unused * data , void * info )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSAsyncCallback(s := input_s; callbackType := input_callbackType; address := input_address; data := input_data; info := input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16f3d21c09ed15a4"></a>
## `redisMacOSAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `redisAsyncCtx` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `runLoop` | `CFRunLoopRef` | Parameter of the source C declaration. |

```c
static int redisMacOSAttach ( redisAsyncContext * redisAsyncCtx , CFRunLoopRef runLoop )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSAttach(redisAsyncCtx := input_redisAsyncCtx; runLoop := input_runLoop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a6f21834bd8d1de"></a>
## `redisMacOSCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisMacOSCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0622d992e302e6d"></a>
## `redisMacOSDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisMacOSDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf81fd622f32f667"></a>
## `redisMacOSDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static void redisMacOSDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisMacOSDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ad03d3962b1d439"></a>
## `redisModuleAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleAddRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleAddRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9eb677e93dfe3e5e"></a>
## `redisModuleAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleAddWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleAddWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e0f05508d838d2e2"></a>
## `redisModuleAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `module_ctx` | `RedisModuleCtx *` | Parameter of the source C declaration. |

```c
static inline int redisModuleAttach ( redisAsyncContext * ac , RedisModuleCtx * module_ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleAttach(ac := input_ac; module_ctx := input_module_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57cf7dc4da8adab9"></a>
## `redisModuleCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleCleanup ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleCleanup(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_512bbb171abeae85"></a>
## `redisModuleCompatibilityCheck`

### Arguments

No arguments.

```c
static inline int redisModuleCompatibilityCheck ( void )
```

Check if Redis version is compatible with the adapter.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleCompatibilityCheck()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)


<a id="method-capi_058c456774b376fc"></a>
## `redisModuleDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleDelRead ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleDelRead(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e1f7947ecaa73fd3"></a>
## `redisModuleDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleDelWrite ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleDelWrite(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a2392adc836261a"></a>
## `redisModuleReadEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `mask` | `int` | Parameter of the source C declaration. |

```c
static inline void redisModuleReadEvent ( int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleReadEvent(fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9e5f631d07221ae"></a>
## `redisModuleSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static inline void redisModuleSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleSetTimeout(privdata := input_privdata; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b45cf12e162eb917"></a>
## `redisModuleStopTimer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleStopTimer ( void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleStopTimer(privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e9bf1dc624607b2"></a>
## `redisModuleTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `RedisModuleCtx *` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |

```c
static inline void redisModuleTimeout ( RedisModuleCtx * ctx , void * privdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleTimeout(ctx := input_ctx; privdata := input_privdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bceb9a0ad00e5ed"></a>
## `redisModuleWriteEvent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `mask` | `int` | Parameter of the source C declaration. |

```c
static inline void redisModuleWriteEvent ( int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisModuleWriteEvent(fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8c1f4162486ba59"></a>
## `redisNetClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
void redisNetClose ( redisContext * c )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisNetClose(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_596f8725306fd670"></a>
## `redisNetRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `buf` | `char *` | Parameter of the source C declaration. |
| `bufcap` | `size_t` | Parameter of the source C declaration. |

```c
ssize_t redisNetRead ( redisContext * c , char * buf , size_t bufcap )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
db\redis\hiredis\redisNetRead(c := input_c; buf := input_buf; bufcap := input_bufcap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34fec9fb989d494c"></a>
## `redisNetWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
ssize_t redisNetWrite ( redisContext * c )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
db\redis\hiredis\redisNetWrite(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43dd209abb78b890"></a>
## `redisPollAddRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |

```c
static void redisPollAddRead ( void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollAddRead(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8ee4f1a9f53c0f8"></a>
## `redisPollAddWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |

```c
static void redisPollAddWrite ( void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollAddWrite(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da040babca26d447"></a>
## `redisPollAttach`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisPollAttach(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e473b63e32f63b44"></a>
## `redisPollCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |

```c
static void redisPollCleanup ( void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollCleanup(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a7aa526e2cc8594"></a>
## `redisPollDelRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |

```c
static void redisPollDelRead ( void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollDelRead(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4470f35adac0394"></a>
## `redisPollDelWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |

```c
static void redisPollDelWrite ( void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollDelWrite(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_747b5fe698787578"></a>
## `redisPollGetNow`

### Arguments

No arguments.

```c
static double redisPollGetNow ( void )
```

**Native result:** `double`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollGetNow()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2bfe5df84cc577d6"></a>
## `redisPollScheduleTimer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |
| `tv` | `struct timeval` | Parameter of the source C declaration. |

```c
static void redisPollScheduleTimer ( void * data , struct timeval tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollScheduleTimer(data := input_data; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84c7c7d74a5b2376"></a>
## `redisPollTick`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `timeout` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\redisPollTick(ac := input_ac; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52) · [example-poll.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L59)


<a id="method-capi_8e22746b40b4a3f1"></a>
## `redisPollTimevalToDouble`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tv` | `struct timeval *` | Parameter of the source C declaration. |

```c
static double redisPollTimevalToDouble ( struct timeval * tv )
```

**Native result:** `double`.

**Call shape:**

```lm2
db\redis\hiredis\redisPollTimevalToDouble(tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24f2ad1183e3ec27"></a>
## `redisReaderCreate`

### Arguments

No arguments.

```c
redisReader * redisReaderCreate ( void )
```

**Native result:** `redisReader *`.

**Call shape:**

```lm2
db\redis\hiredis\redisReaderCreate()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b43120338b695dd9"></a>
## `redisReaderCreateWithFunctions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `redisReplyObjectFunctions *` | Parameter of the source C declaration. |

```c
redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )
```

Public API for the protocol parser.

**Native result:** `redisReader *`.

**Call shape:**

```lm2
db\redis\hiredis\redisReaderCreateWithFunctions(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121)


<a id="method-capi_c5165d3c00919540"></a>
## `redisReaderFeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `redisReader *` | Parameter of the source C declaration. |
| `buf` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
int redisReaderFeed ( redisReader * r , const char * buf , size_t len )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisReaderFeed(r := input_r; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d82c0eef00b0154"></a>
## `redisReaderFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `redisReader *` | Parameter of the source C declaration. |

```c
void redisReaderFree ( redisReader * r )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redisReaderFree(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_79e1f0601dcfe170"></a>
## `redisReaderGetReply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `redisReader *` | Parameter of the source C declaration. |
| `reply` | `void * *` | Parameter of the source C declaration. |

```c
int redisReaderGetReply ( redisReader * r , void * * reply )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisReaderGetReply(r := input_r; reply := input_reply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44152a5735857fa5"></a>
## `redisReconnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
int redisReconnect ( redisContext * c )
```

Reconnect the given context using the saved information.

This re-uses the exact same connect options as in the initial connection.
host, ip (or path), timeout and bind address are reused,
flags are used unmodified from the existing context.

Returns REDIS_OK on successful connect or REDIS_ERR otherwise.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisReconnect(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)


<a id="method-capi_568167b3f322b8d6"></a>
## `redisSSLContextGetError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `error` | `redisSSLContextError` | Parameter of the source C declaration. |

```c
const char * redisSSLContextGetError ( redisSSLContextError error )
```

Return the error message corresponding with the specified error code.

redisSSLContext helper context destruction.

**Native result:** `const char *`.

**Call shape:**

```lm2
db\redis\hiredis\redisSSLContextGetError(error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102) · [hiredis_ssl.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L106)


<a id="method-capi_689f3fd55904c3b9"></a>
## `redisSetPushCallback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `fn` | `redisPushFn *` | Parameter of the source C declaration. |

```c
redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )
```

Set a user provided RESP3 PUSH handler and return any old one set.

**Native result:** `redisPushFn *`.

**Call shape:**

```lm2
db\redis\hiredis\redisSetPushCallback(c := input_c; fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)


<a id="method-capi_45f0944409996f9b"></a>
## `redisSetTcpNoDelay`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |

```c
int redisSetTcpNoDelay ( redisContext * c )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisSetTcpNoDelay(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fab36c0cf739fdb4"></a>
## `redisSetTcpUserTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `timeout` | `unsigned int` | Parameter of the source C declaration. |

```c
int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

Set the socket option TCP_USER_TIMEOUT.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisSetTcpUserTimeout(c := input_c; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)


<a id="method-capi_88032263b64c4a77"></a>
## `redisSetTimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `tv` | `const struct timeval` | Parameter of the source C declaration. |

```c
int redisSetTimeout ( redisContext * c , const struct timeval tv )
```

Set read/write timeout on a blocking socket.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisSetTimeout(c := input_c; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)


<a id="method-capi_e21ced71d3f77542"></a>
## `redis_source_add_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `gpointer` | Parameter of the source C declaration. |

```c
static void redis_source_add_read ( gpointer data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_add_read(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4add2314b4811bfb"></a>
## `redis_source_add_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `gpointer` | Parameter of the source C declaration. |

```c
static void redis_source_add_write ( gpointer data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_add_write(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d79dc39de175364d"></a>
## `redis_source_check`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `GSource *` | Parameter of the source C declaration. |

```c
static gboolean redis_source_check ( GSource * source )
```

**Native result:** `gboolean`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_check(source := input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34b877c2c0ab18a9"></a>
## `redis_source_cleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `gpointer` | Parameter of the source C declaration. |

```c
static void redis_source_cleanup ( gpointer data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_cleanup(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41b5d1a93d1a3243"></a>
## `redis_source_del_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `gpointer` | Parameter of the source C declaration. |

```c
static void redis_source_del_read ( gpointer data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_del_read(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c447784ef3bbdf40"></a>
## `redis_source_del_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `gpointer` | Parameter of the source C declaration. |

```c
static void redis_source_del_write ( gpointer data )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_del_write(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6ba2717bf01f030"></a>
## `redis_source_dispatch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `GSource *` | Parameter of the source C declaration. |
| `callback` | `GSourceFunc` | Parameter of the source C declaration. |
| `user_data` | `gpointer` | Parameter of the source C declaration. |

```c
static gboolean redis_source_dispatch ( GSource * source , GSourceFunc callback , gpointer user_data )
```

**Native result:** `gboolean`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_dispatch(source := input_source; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_058192825da3ede6"></a>
## `redis_source_finalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `GSource *` | Parameter of the source C declaration. |

```c
static void redis_source_finalize ( GSource * source )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_finalize(source := input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff9f3f142ed2ba79"></a>
## `redis_source_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |

```c
static GSource * redis_source_new ( redisAsyncContext * ac )
```

**Native result:** `GSource *`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_new(ac := input_ac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93d55d746da9d125"></a>
## `redis_source_prepare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `GSource *` | Parameter of the source C declaration. |
| `timeout_` | `gint *` | Parameter of the source C declaration. |

```c
static gboolean redis_source_prepare ( GSource * source , gint * timeout_ )
```

**Native result:** `gboolean`.

**Call shape:**

```lm2
db\redis\hiredis\redis_source_prepare(source := input_source; timeout_ := input_timeout_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dbfbe2817adb86ab"></a>
## `redisvAppendCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )
```

Write a command to the output buffer. Use these functions in blocking mode to get a pipeline of commands.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisvAppendCommand(c := input_c; format := input_format; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)


<a id="method-capi_22af62533c2900ae"></a>
## `redisvAsyncCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ac` | `redisAsyncContext *` | Parameter of the source C declaration. |
| `fn` | `redisCallbackFn *` | Parameter of the source C declaration. |
| `privdata` | `void *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )
```

Command functions for an async context. Write the command to the output buffer and register the provided callback.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisvAsyncCommand(ac := input_ac; fn := input_fn; privdata := input_privdata; format := input_format; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)


<a id="method-capi_7574b3cb7b6069d2"></a>
## `redisvCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `redisContext *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
void * redisvCommand ( redisContext * c , const char * format , va_list ap )
```

Issue a command to Redis. In a blocking context, it is identical to calling redisAppendCommand, followed by redisGetReply. The function will return NULL if there was an error in performing the request, otherwise it will return the reply. In a non-blocking context, it is identical to calling only redisAppendCommand and will always return NULL.

**Native result:** `void *`.

**Call shape:**

```lm2
db\redis\hiredis\redisvCommand(c := input_c; format := input_format; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)


<a id="method-capi_1a0bf8e8a4c09416"></a>
## `redisvFormatCommand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `target` | `char * *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
int redisvFormatCommand ( char * * target , const char * format , va_list ap )
```

Functions to format a command according to the protocol.

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\redisvFormatCommand(target := input_target; format := input_format; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)


<a id="method-capi_5ea7d1363dddcc81"></a>
## `sdsAllocPtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
void * sdsAllocPtr ( sds s )
```

Return the pointer of the actual SDS allocation (normally SDS strings are referenced by the start of the string buffer).

**Native result:** `void *`.

**Call shape:**

```lm2
db\redis\hiredis\sdsAllocPtr(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)


<a id="method-capi_c372b436a49df255"></a>
## `sdsAllocSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
size_t sdsAllocSize ( sds s )
```

Return the total size of the allocation of the specifed sds string, including: 1) The sds header before the pointer. 2) The string. 3) The free buffer at the end if any. 4) The implicit null term.

**Native result:** `size_t`.

**Call shape:**

```lm2
db\redis\hiredis\sdsAllocSize(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)


<a id="method-capi_d65909a53c2109f9"></a>
## `sdsIncrLen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `incr` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdsIncrLen(s := input_s; incr := input_incr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)


<a id="method-capi_625857ea8da979dd"></a>
## `sdsMakeRoomFor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `addlen` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdsMakeRoomFor(s := input_s; addlen := input_addlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265) · [sds.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266)


<a id="method-capi_0e8553d2517efa63"></a>
## `sdsRemoveFreeSpace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
sds sdsRemoveFreeSpace ( sds s )
```

Reallocate the sds string so that it has no free space at the end. The contained string remains not altered, but next concatenation operations will require a reallocation.

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsRemoveFreeSpace(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)


<a id="method-capi_3140008981a5ca51"></a>
## `sdsTest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `argc` | `int` | Parameter of the source C declaration. |
| `argv` | `char * [ ]` | Parameter of the source C declaration. |

```c
int sdsTest ( int argc , char * argv [ ] )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\sdsTest(argc := input_argc; argv := input_argv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cff81671f128a4bf"></a>
## `sds_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
void sds_free ( void * ptr )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sds_free(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1195bd3f70855df0"></a>
## `sds_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sds_malloc(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272) · [sds.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276)


<a id="method-capi_d5f2eea9b536de88"></a>
## `sds_realloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * sds_realloc ( void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
db\redis\hiredis\sds_realloc(ptr := input_ptr; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a07f1f7b78e3037c"></a>
## `sdsalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const sds` | Parameter of the source C declaration. |

```c
static inline size_t sdsalloc ( const sds s )
```

sdsalloc() = sdsavail() + sdslen()

**Native result:** `size_t`.

**Call shape:**

```lm2
db\redis\hiredis\sdsalloc(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)


<a id="method-capi_6f092252bab7e64b"></a>
## `sdsavail`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const sds` | Parameter of the source C declaration. |

```c
static inline size_t sdsavail ( const sds s )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
db\redis\hiredis\sdsavail(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c663a12f3c6c3465"></a>
## `sdscat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `t` | `const char *` | Parameter of the source C declaration. |

```c
sds sdscat ( sds s , const char * t )
```

Append the specified null termianted C string to the sds string 's'.

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscat(s := input_s; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)


<a id="method-capi_ea1817eabf280a90"></a>
## `sdscatfmt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `fmt` | `char const *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
sds sdscatfmt ( sds s , char const * fmt , ... )
```

**Native result:** `sds`.

**Call form:** variadic arguments require a finite typed specialization

Source: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_770021b9490020c8"></a>
## `sdscatlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `t` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
sds sdscatlen ( sds s , const void * t , size_t len )
```

Append the specified binary-safe string pointed by 't' of 'len' bytes to the end of the specified sds string 's'.

After the call, the passed sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscatlen(s := input_s; t := input_t; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)


<a id="method-capi_22804c7b2d8d47ab"></a>
## `sdscatprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `sds`.

**Call form:** variadic arguments require a finite typed specialization

Source: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15a8ebc275173bed"></a>
## `sdscatrepr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `p` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
sds sdscatrepr ( sds s , const char * p , size_t len )
```

Append to the sds string "s" an escaped string representation where all the non-printable characters (tested with isprint()) are turned into escapes in the form "\n\r\a...." or "\x<hex-number>".

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscatrepr(s := input_s; p := input_p; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)


<a id="method-capi_1219456f18aa2970"></a>
## `sdscatsds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `t` | `const sds` | Parameter of the source C declaration. |

```c
sds sdscatsds ( sds s , const sds t )
```

Append the specified sds 't' to the existing sds 's'.

After the call, the modified sds string is no longer valid and all the
references must be substituted with the new pointer returned by the call.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscatsds(s := input_s; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)


<a id="method-capi_36effcd5d7e6769b"></a>
## `sdscatvprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
sds sdscatvprintf ( sds s , const char * fmt , va_list ap )
```

Like sdscatprintf() but gets va_list instead of being variadic.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscatvprintf(s := input_s; fmt := input_fmt; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)


<a id="method-capi_904e39db26b10c4f"></a>
## `sdsclear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
void sdsclear ( sds s )
```

Modify an sds string in-place to make it empty (zero length). However all the existing buffer is not discarded but set as free space so that next append operations will not require allocations up to the number of bytes previously available.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdsclear(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)


<a id="method-capi_eb5f7451e448fa2e"></a>
## `sdscmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const sds` | Parameter of the source C declaration. |
| `s2` | `const sds` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdscmp(s1 := input_s1; s2 := input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)


<a id="method-capi_b4ce178c3dd22948"></a>
## `sdscpy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `t` | `const char *` | Parameter of the source C declaration. |

```c
sds sdscpy ( sds s , const char * t )
```

Like sdscpylen() but 't' must be a null-terminated string so that the length of the string is obtained with strlen().

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscpy(s := input_s; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)


<a id="method-capi_208fff52ff97d2c0"></a>
## `sdscpylen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `t` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
sds sdscpylen ( sds s , const char * t , size_t len )
```

Destructively modify the sds string 's' to hold the specified binary safe string pointed by 't' of length 'len' bytes.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdscpylen(s := input_s; t := input_t; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)


<a id="method-capi_2573fd0ba47db05c"></a>
## `sdsdup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const sds` | Parameter of the source C declaration. |

```c
sds sdsdup ( const sds s )
```

Duplicate an sds string.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsdup(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)


<a id="method-capi_71b9a254666d4ec2"></a>
## `sdsempty`

### Arguments

No arguments.

```c
sds sdsempty ( void )
```

Create an empty (zero length) sds string. Even in this case the string always has an implicit null term.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsempty()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)


<a id="method-capi_571e7a3d75625160"></a>
## `sdsfree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
void sdsfree ( sds s )
```

Free an sds string. No operation is performed if 's' is NULL.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdsfree(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)


<a id="method-capi_6070977ddb5dcee7"></a>
## `sdsfreesplitres`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tokens` | `sds *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |

```c
void sdsfreesplitres ( sds * tokens , int count )
```

Free the result returned by sdssplitlen(), or do nothing if 'tokens' is NULL.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdsfreesplitres(tokens := input_tokens; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)


<a id="method-capi_7bc95fdc5e030697"></a>
## `sdsfromlonglong`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `long long` | Parameter of the source C declaration. |

```c
sds sdsfromlonglong ( long long value )
```

Create an sds string from a long long value. It is much faster than:

sdscatprintf(sdsempty(),"%lld\n", value);

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsfromlonglong(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)


<a id="method-capi_e28f98ce51d45b5a"></a>
## `sdsgrowzero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
sds sdsgrowzero ( sds s , size_t len )
```

Grow the sds to have the specified length. Bytes that were not part of the original length of the sds will be set to zero.

if the specified length is smaller than the current length, no operation
is performed.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsgrowzero(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)


<a id="method-capi_ac4646f1a3f022cb"></a>
## `sdsinclen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `inc` | `size_t` | Parameter of the source C declaration. |

```c
static inline void sdsinclen ( sds s , size_t inc )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdsinclen(s := input_s; inc := input_inc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62cc635fee6ac47e"></a>
## `sdsjoin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `argv` | `char * *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `sep` | `char *` | Parameter of the source C declaration. |

```c
sds sdsjoin ( char * * argv , int argc , char * sep )
```

Join an array of C strings using the specified separator (also a C string). Returns the result as an sds string.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsjoin(argv := input_argv; argc := input_argc; sep := input_sep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)


<a id="method-capi_1aeb3ac667375cb6"></a>
## `sdsjoinsds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `argv` | `sds *` | Parameter of the source C declaration. |
| `argc` | `int` | Parameter of the source C declaration. |
| `sep` | `const char *` | Parameter of the source C declaration. |
| `seplen` | `size_t` | Parameter of the source C declaration. |

```c
sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )
```

Like sdsjoin, but joins an array of SDS strings.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsjoinsds(argv := input_argv; argc := input_argc; sep := input_sep; seplen := input_seplen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)


<a id="method-capi_7c33f7f035161c35"></a>
## `sdslen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const sds` | Parameter of the source C declaration. |

```c
static inline size_t sdslen ( const sds s )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
db\redis\hiredis\sdslen(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb6a6d6763f47f98"></a>
## `sdsmapchars`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `from` | `const char *` | Parameter of the source C declaration. |
| `to` | `const char *` | Parameter of the source C declaration. |
| `setlen` | `size_t` | Parameter of the source C declaration. |

```c
sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )
```

Modify the string substituting all the occurrences of the set of characters specified in the 'from' string to the corresponding character in the 'to' array.

For instance: sdsmapchars(mystring, "ho", "01", 2)
will have the effect of turning the string "hello" into "0ell1".

The function returns the sds string pointer, that is always the same
as the input pointer since no resize is needed.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsmapchars(s := input_s; from := input_from; to := input_to; setlen := input_setlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)


<a id="method-capi_de12b44eb4bf15d6"></a>
## `sdsnew`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `init` | `const char *` | Parameter of the source C declaration. |

```c
sds sdsnew ( const char * init )
```

Create a new sds string starting from a null terminated C string.

**Native result:** `sds`.

**Call shape:**

```lm2
db\redis\hiredis\sdsnew(init := input_init)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)


<a id="method-capi_de7fa1cce642e54b"></a>
## `sdsnewlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `init` | `const void *` | Parameter of the source C declaration. |
| `initlen` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdsnewlen(init := input_init; initlen := input_initlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)


<a id="method-capi_89268329fd5df91a"></a>
## `sdsrange`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `start` | `ssize_t` | Parameter of the source C declaration. |
| `end` | `ssize_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdsrange(s := input_s; start := input_start; end := input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)


<a id="method-capi_b8a0ebd788edd852"></a>
## `sdssetalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `newlen` | `size_t` | Parameter of the source C declaration. |

```c
static inline void sdssetalloc ( sds s , size_t newlen )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdssetalloc(s := input_s; newlen := input_newlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ef63e9b3ad0032a"></a>
## `sdssetlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `newlen` | `size_t` | Parameter of the source C declaration. |

```c
static inline void sdssetlen ( sds s , size_t newlen )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdssetlen(s := input_s; newlen := input_newlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ecdf24d0dd115d4"></a>
## `sdssplitargs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `line` | `const char *` | Parameter of the source C declaration. |
| `argc` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdssplitargs(line := input_line; argc := input_argc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)


<a id="method-capi_0b17891cf6ecd908"></a>
## `sdssplitlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `sep` | `const char *` | Parameter of the source C declaration. |
| `seplen` | `int` | Parameter of the source C declaration. |
| `count` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdssplitlen(s := input_s; len := input_len; sep := input_sep; seplen := input_seplen; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)


<a id="method-capi_dcd2fb8040cfc31d"></a>
## `sdstolower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
void sdstolower ( sds s )
```

Apply tolower() to every character of the sds string 's'.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdstolower(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)


<a id="method-capi_6c891d56da70276e"></a>
## `sdstoupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

```c
void sdstoupper ( sds s )
```

Apply toupper() to every character of the sds string 's'.

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\sdstoupper(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)


<a id="method-capi_0b44087a60a6b5ad"></a>
## `sdstrim`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |
| `cset` | `const char *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdstrim(s := input_s; cset := input_cset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)


<a id="method-capi_945373c122e9a167"></a>
## `sdsupdatelen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `sds` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
db\redis\hiredis\sdsupdatelen(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)


<a id="method-capi_d8ac9ee770ed0bec"></a>
## `win32_bind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `addr` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `addrlen` | `socklen_t` | Parameter of the source C declaration. |

```c
int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_bind(sockfd := input_sockfd; addr := input_addr; addrlen := input_addrlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7762eb72fa5f09e"></a>
## `win32_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `SOCKET` | Parameter of the source C declaration. |

```c
int win32_close ( SOCKET fd )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_close(fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e6b308cc80313b5"></a>
## `win32_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `addr` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `addrlen` | `socklen_t` | Parameter of the source C declaration. |

```c
int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_connect(sockfd := input_sockfd; addr := input_addr; addrlen := input_addrlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5720252c7608f449"></a>
## `win32_freeaddrinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `struct addrinfo *` | Parameter of the source C declaration. |

```c
void win32_freeaddrinfo ( struct addrinfo * res )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\redis\hiredis\win32_freeaddrinfo(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a67ff95e916f58c"></a>
## `win32_gai_strerror`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `errcode` | `int` | Parameter of the source C declaration. |

```c
const char * win32_gai_strerror ( int errcode )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
db\redis\hiredis\win32_gai_strerror(errcode := input_errcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5101ecdadc8fa69f"></a>
## `win32_getaddrinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `const char *` | Parameter of the source C declaration. |
| `service` | `const char *` | Parameter of the source C declaration. |
| `hints` | `const struct addrinfo *` | Parameter of the source C declaration. |
| `res` | `struct addrinfo * *` | Parameter of the source C declaration. |

```c
int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )
```

Emulate the parts of the BSD socket API that we need (override the winsock signatures).

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_getaddrinfo(node := input_node; service := input_service; hints := input_hints; res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60)


<a id="method-capi_3b181a98bef1d52c"></a>
## `win32_getsockopt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `optname` | `int` | Parameter of the source C declaration. |
| `optval` | `void *` | Parameter of the source C declaration. |
| `optlen` | `socklen_t *` | Parameter of the source C declaration. |

```c
int win32_getsockopt ( SOCKET sockfd , int level , int optname , void * optval , socklen_t * optlen )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_getsockopt(sockfd := input_sockfd; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7627eb20901d8dc"></a>
## `win32_ioctl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `SOCKET` | Parameter of the source C declaration. |
| `request` | `unsigned long` | Parameter of the source C declaration. |
| `argp` | `unsigned long *` | Parameter of the source C declaration. |

```c
int win32_ioctl ( SOCKET fd , unsigned long request , unsigned long * argp )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_ioctl(fd := input_fd; request := input_request; argp := input_argp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ef10083ac492e03"></a>
## `win32_poll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fds` | `struct pollfd *` | Parameter of the source C declaration. |
| `nfds` | `nfds_t` | Parameter of the source C declaration. |
| `timeout` | `int` | Parameter of the source C declaration. |

```c
int win32_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fec60fdb93692e5e"></a>
## `win32_recv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
ssize_t win32_recv ( SOCKET sockfd , void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
db\redis\hiredis\win32_recv(sockfd := input_sockfd; buf := input_buf; len := input_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cafc390fc89a60a"></a>
## `win32_redisKeepAlive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `interval_ms` | `int` | Parameter of the source C declaration. |

```c
int win32_redisKeepAlive ( SOCKET sockfd , int interval_ms )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_redisKeepAlive(sockfd := input_sockfd; interval_ms := input_interval_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3494eb43032b7283"></a>
## `win32_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `buf` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
db\redis\hiredis\win32_send(sockfd := input_sockfd; buf := input_buf; len := input_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_397aa8afc2818807"></a>
## `win32_setsockopt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sockfd` | `SOCKET` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `optname` | `int` | Parameter of the source C declaration. |
| `optval` | `const void *` | Parameter of the source C declaration. |
| `optlen` | `socklen_t` | Parameter of the source C declaration. |

```c
int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\redis\hiredis\win32_setsockopt(sockfd := input_sockfd; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_65f8b3864284898b"></a>
## `win32_socket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `domain` | `int` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |
| `protocol` | `int` | Parameter of the source C declaration. |

```c
SOCKET win32_socket ( int domain , int type , int protocol )
```

**Native result:** `SOCKET`.

**Call shape:**

```lm2
db\redis\hiredis\win32_socket(domain := input_domain; type := input_type; protocol := input_protocol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
