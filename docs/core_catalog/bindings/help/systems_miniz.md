# systems:miniz — method reference

Pinned source version: `3.1.2`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_c59c05919ff2347f"></a>
## `adler32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `adler` | `mz_ulong` | Parameter of the source C declaration. |
| `ptr` | `const unsigned char *` | Parameter of the source C declaration. |
| `buf_len` | `size_t` | Parameter of the source C declaration. |

```c
static mz_ulong adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\adler32(adler := input_adler; ptr := input_ptr; buf_len := input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc952607fe3b0677"></a>
## `compress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
static int compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\compress(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:526](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L526)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4ba37a309eadc2d"></a>
## `compress2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |

```c
static int compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\compress2(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; source_len := input_source_len; level := input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:530](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L530)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_176c324ae8a006ed"></a>
## `compressBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
static mz_ulong compressBound ( mz_ulong source_len )
```

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\compressBound(source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:534](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L534)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0506acf5bd86049"></a>
## `crc32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `crc` | `mz_ulong` | Parameter of the source C declaration. |
| `ptr` | `const unsigned char *` | Parameter of the source C declaration. |
| `buf_len` | `size_t` | Parameter of the source C declaration. |

```c
static mz_ulong crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\crc32(crc := input_crc; ptr := input_ptr; buf_len := input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c49669106104b040"></a>
## `deflate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `flush` | `int` | Parameter of the source C declaration. |

```c
static int deflate ( mz_streamp pStream , int flush )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\deflate(pStream := input_pStream; flush := input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:514](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L514)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3d8d8ba3bad46b9"></a>
## `deflateBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
static mz_ulong deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\deflateBound(pStream := input_pStream; source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:522](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L522)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39dd0fd99208c9a9"></a>
## `deflateEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
static int deflateEnd ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\deflateEnd(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:518](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L518)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ee4f2b0d810cc13"></a>
## `deflateInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |

```c
static int deflateInit ( mz_streamp pStream , int level )
```

Compatiblity with zlib API. See called functions for documentation

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\deflateInit(pStream := input_pStream; level := input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:501](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L501) · [miniz.h:502](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L502)


<a id="method-capi_4e91f329c21442f9"></a>
## `deflateInit2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `window_bits` | `int` | Parameter of the source C declaration. |
| `mem_level` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |

```c
static int deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\deflateInit2(pStream := input_pStream; level := input_level; method := input_method; window_bits := input_window_bits; mem_level := input_mem_level; strategy := input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:506](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L506)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d26dff42507450a"></a>
## `deflateReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
static int deflateReset ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\deflateReset(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:510](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd94906b923cea9d"></a>
## `inflate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `flush` | `int` | Parameter of the source C declaration. |

```c
static int inflate ( mz_streamp pStream , int flush )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\inflate(pStream := input_pStream; flush := input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:557](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_623881289b95a8ec"></a>
## `inflateEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
static int inflateEnd ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\inflateEnd(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:562](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3cf9c1a34b51209b"></a>
## `inflateInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
static int inflateInit ( mz_streamp pStream )
```

Compatiblity with zlib API. See called functions for documentation

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\inflateInit(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:541](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L541) · [miniz.h:542](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)


<a id="method-capi_5b4ec32cbf080efb"></a>
## `inflateInit2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `window_bits` | `int` | Parameter of the source C declaration. |

```c
static int inflateInit2 ( mz_streamp pStream , int window_bits )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\inflateInit2(pStream := input_pStream; window_bits := input_window_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:547](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c59fc88027dc901d"></a>
## `inflateReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
static int inflateReset ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\inflateReset(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:552](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7687a9cdfa1ee41d"></a>
## `miniz_def_alloc_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opaque` | `void *` | Parameter of the source C declaration. |
| `items` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
extern MINIZ_EXPORT void * miniz_def_alloc_func ( void * opaque , size_t items , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\miniz_def_alloc_func(opaque := input_opaque; items := input_items; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_common.h:80](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_58f211be646b16de"></a>
## `miniz_def_free_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opaque` | `void *` | Parameter of the source C declaration. |
| `address` | `void *` | Parameter of the source C declaration. |

```c
extern MINIZ_EXPORT void miniz_def_free_func ( void * opaque , void * address )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\miniz\miniz_def_free_func(opaque := input_opaque; address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_common.h:81](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ffb49fc8737b301"></a>
## `miniz_def_realloc_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opaque` | `void *` | Parameter of the source C declaration. |
| `address` | `void *` | Parameter of the source C declaration. |
| `items` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
extern MINIZ_EXPORT void * miniz_def_realloc_func ( void * opaque , void * address , size_t items , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\miniz_def_realloc_func(opaque := input_opaque; address := input_address; items := input_items; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_common.h:82](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8b4c65c54f7017d"></a>
## `mz_adler32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `adler` | `mz_ulong` | Parameter of the source C declaration. |
| `ptr` | `const unsigned char *` | Parameter of the source C declaration. |
| `buf_len` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_ulong mz_adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

------------------- zlib-style API's

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\mz_adler32(adler := input_adler; ptr := input_ptr; buf_len := input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249) · [miniz.h:250](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)


<a id="method-capi_72023918e9f80a10"></a>
## `mz_compress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

Returns MZ_OK on success, or one of the error codes from mz_deflate() on failure.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_compress(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:401](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L401) · [miniz.h:402](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L402)


<a id="method-capi_555c2ee30d704c4f"></a>
## `mz_compress2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_compress2(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; source_len := input_source_len; level := input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:403](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L403)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3b4f0cf04ba26ce"></a>
## `mz_compressBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_ulong mz_compressBound ( mz_ulong source_len )
```

mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\mz_compressBound(source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L405) · [miniz.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L406)


<a id="method-capi_21c948acc80dbbdd"></a>
## `mz_crc32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `crc` | `mz_ulong` | Parameter of the source C declaration. |
| `ptr` | `const unsigned char *` | Parameter of the source C declaration. |
| `buf_len` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_ulong mz_crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\mz_crc32(crc := input_crc; ptr := input_ptr; buf_len := input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)


<a id="method-capi_40d79121165e2875"></a>
## `mz_deflate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `flush` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_deflate ( mz_streamp pStream , int flush )
```

MZ_BUF_ERROR if no forward progress is possible because the input and/or output buffers are empty. (Fill up the input buffer or free up some output space and try again.)

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_deflate(pStream := input_pStream; flush := input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:388](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L388) · [miniz.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L389)


<a id="method-capi_05b18431bedbddd3"></a>
## `mz_deflateBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_ulong mz_deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.

**Native result:** `mz_ulong`.

**Call shape:**

```lm2
archive\miniz\mz_deflateBound(pStream := input_pStream; source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:397](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L397) · [miniz.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L398)


<a id="method-capi_fd55cfad963f3f8e"></a>
## `mz_deflateEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_deflateEnd ( mz_streamp pStream )
```

MZ_STREAM_ERROR if the stream is bogus.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_deflateEnd(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:394](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L394) · [miniz.h:395](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L395)


<a id="method-capi_8b160baf0bceddbb"></a>
## `mz_deflateInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_deflateInit ( mz_streamp pStream , int level )
```

MZ_MEM_ERROR on out of memory.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_deflateInit(pStream := input_pStream; level := input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L366) · [miniz.h:367](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L367)


<a id="method-capi_09a1b5e3c4e812f4"></a>
## `mz_deflateInit2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `window_bits` | `int` | Parameter of the source C declaration. |
| `mem_level` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )
```

mem_level must be between [1, 9] (it's checked but ignored by miniz.c)

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_deflateInit2(pStream := input_pStream; level := input_level; method := input_method; window_bits := input_window_bits; mem_level := input_mem_level; strategy := input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:373](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L373) · [miniz.h:374](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L374)


<a id="method-capi_98558f4f5728cb97"></a>
## `mz_deflateReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_deflateReset ( mz_streamp pStream )
```

Quickly resets a compressor without having to reallocate anything. Same as calling mz_deflateEnd() followed by mz_deflateInit()/mz_deflateInit2().

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_deflateReset(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:376](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L376) · [miniz.h:377](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L377)


<a id="method-capi_4b26e7e3cf4f523a"></a>
## `mz_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT const char * mz_error ( int err )
```

Returns a string description of the specified error code, or NULL if the error code is invalid.

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\miniz\mz_error(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:447](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L447) · [miniz.h:448](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)


<a id="method-capi_0ec4fb639fcb5067"></a>
## `mz_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void mz_free ( void * p )
```

mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.

**Native result:** `void`.

**Call shape:**

```lm2
archive\miniz\mz_free(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L245) · [miniz.h:246](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)


<a id="method-capi_0a7f37cc739377f8"></a>
## `mz_inflate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `flush` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_inflate ( mz_streamp pStream , int flush )
```

with more input data, or with more room in the output buffer (except when using single call decompression, described above).

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_inflate(pStream := input_pStream; flush := input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:435](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L435) · [miniz.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)


<a id="method-capi_9709811cc931661c"></a>
## `mz_inflateEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_inflateEnd ( mz_streamp pStream )
```

Deinitializes a decompressor.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_inflateEnd(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L438) · [miniz.h:439](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)


<a id="method-capi_213613305d65ad73"></a>
## `mz_inflateInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_inflateInit ( mz_streamp pStream )
```

Initializes a decompressor.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_inflateInit(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:412](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L412) · [miniz.h:413](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)


<a id="method-capi_fbbab96256893106"></a>
## `mz_inflateInit2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |
| `window_bits` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_inflateInit2 ( mz_streamp pStream , int window_bits )
```

window_bits must be MZ_DEFAULT_WINDOW_BITS (to parse zlib header/footer) or -MZ_DEFAULT_WINDOW_BITS (raw deflate).

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_inflateInit2(pStream := input_pStream; window_bits := input_window_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L416) · [miniz.h:417](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)


<a id="method-capi_6fd6c34ea861706f"></a>
## `mz_inflateReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_inflateReset ( mz_streamp pStream )
```

Quickly resets a compressor without having to reallocate anything. Same as calling mz_inflateEnd() followed by mz_inflateInit()/mz_inflateInit2().

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_inflateReset(pStream := input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:419](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L419) · [miniz.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)


<a id="method-capi_a6632eacde0ce3b4"></a>
## `mz_uncompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

Returns MZ_OK on success, or one of the error codes from mz_inflate() on failure.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_uncompress(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:442](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L442) · [miniz.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L443)


<a id="method-capi_7b92bb30ed781088"></a>
## `mz_uncompress2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `pSource_len` | `mz_ulong *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_uncompress2(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; pSource_len := input_pSource_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L444)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52afddc21123888e"></a>
## `mz_version`

### Arguments

No arguments.

```c
MINIZ_EXPORT const char * mz_version ( void )
```

Returns the version string of miniz.c.

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\miniz\mz_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [miniz.h:351](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L351) · [miniz.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)


<a id="method-capi_a41c31a5fb0745bc"></a>
## `mz_zip_add_mem_to_archive_file_in_place`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip_filename` | `const char *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `const void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

TODO: Perhaps add an option to leave the existing central dir in place in case the add dies? We could then truncate the file (so the old central dir would be at the end) if something goes wrong.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L436) · [miniz_zip.h:437](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437)


<a id="method-capi_aa4632b7dca09c00"></a>
## `mz_zip_add_mem_to_archive_file_in_place_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip_filename` | `const char *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `const void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |
| `pErr` | `mz_zip_error *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place_v2 ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; pErr := input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_099c57af46554ca3"></a>
## `mz_zip_clear_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_error mz_zip_clear_last_error ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_error`.

**Call shape:**

```lm2
archive\miniz\mz_zip_clear_last_error(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:258](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21edc3a5dfdb25e9"></a>
## `mz_zip_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_end ( mz_zip_archive * pZip )
```

Universal end function - calls either mz_zip_reader_end() or mz_zip_writer_end().

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_end(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L352) · [miniz_zip.h:353](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)


<a id="method-capi_606d07360d716d0f"></a>
## `mz_zip_extract_archive_file_to_heap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip_filename` | `const char *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pSize` | `size_t *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap ( const char * pZip_filename , const char * pArchive_name , size_t * pSize , mz_uint flags )
```

Returns NULL on failure.

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pSize := input_pSize; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L443) · [miniz_zip.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)


<a id="method-capi_8e41cdb6c3e1f423"></a>
## `mz_zip_extract_archive_file_to_heap_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip_filename` | `const char *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pComment` | `const char *` | Parameter of the source C declaration. |
| `pSize` | `size_t *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `pErr` | `mz_zip_error *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap_v2 ( const char * pZip_filename , const char * pArchive_name , const char * pComment , size_t * pSize , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap_v2(pZip_filename := input_pZip_filename; pArchive_name := input_pArchive_name; pComment := input_pComment; pSize := input_pSize; flags := input_flags; pErr := input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:445](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac5ab639c45b18fd"></a>
## `mz_zip_get_archive_file_start_offset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_uint64 mz_zip_get_archive_file_start_offset ( mz_zip_archive * pZip )
```

**Native result:** `mz_uint64`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_archive_file_start_offset(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:248](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f720f9c2ca0bc019"></a>
## `mz_zip_get_archive_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_uint64 mz_zip_get_archive_size ( mz_zip_archive * pZip )
```

**Native result:** `mz_uint64`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_archive_size(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:247](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_677316e56f9910b4"></a>
## `mz_zip_get_central_dir_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT size_t mz_zip_get_central_dir_size ( mz_zip_archive * pZip )
```

The current max supported size is <= MZ_UINT32_MAX.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_central_dir_size(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:289](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L289) · [miniz_zip.h:290](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)


<a id="method-capi_3df01b7b32766438"></a>
## `mz_zip_get_cfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT MZ_FILE * mz_zip_get_cfile ( mz_zip_archive * pZip )
```

**Native result:** `MZ_FILE *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_cfile(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6df54e900dd639c6"></a>
## `mz_zip_get_error_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mz_err` | `mz_zip_error` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT const char * mz_zip_get_error_string ( mz_zip_error mz_err )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_error_string(mz_err := input_mz_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:260](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea8d3f33599b4797"></a>
## `mz_zip_get_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_error mz_zip_get_last_error ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_error`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_last_error(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:259](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c95dbd979ed5591f"></a>
## `mz_zip_get_mode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_mode mz_zip_get_mode ( mz_zip_archive * pZip )
```

------------------- Misc utils

**Native result:** `mz_zip_mode`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_mode(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.c:4671](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4671) · [miniz_zip.h:241](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)


<a id="method-capi_6d359dfce558031b"></a>
## `mz_zip_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_type mz_zip_get_type ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_type`.

**Call shape:**

```lm2
archive\miniz\mz_zip_get_type(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:242](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc118c6b35ce121c"></a>
## `mz_zip_is_zip64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_is_zip64 ( mz_zip_archive * pZip )
```

A file is considered zip64 if it contained a zip64 end of central directory marker, or if it contained any zip64 extended file information fields in the central directory.

Note: Just because the archive is not zip64 doesn't necessarily mean it doesn't have Zip64 extended information extra field, argh.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_is_zip64(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.c:4799](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4799) · [miniz_zip.h:285](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L285) · [miniz_zip.h:286](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L286)


<a id="method-capi_e9df8140cd0e9383"></a>
## `mz_zip_peek_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_error mz_zip_peek_last_error ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_error`.

**Call shape:**

```lm2
archive\miniz\mz_zip_peek_last_error(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:257](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfe6ba38ba6a2fd1"></a>
## `mz_zip_read_archive_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_ofs` | `mz_uint64` | Parameter of the source C declaration. |
| `pBuf` | `void *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT size_t mz_zip_read_archive_data ( mz_zip_archive * pZip , mz_uint64 file_ofs , void * pBuf , size_t n )
```

Reads n bytes of raw archive data, starting at file offset file_ofs, to pBuf.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\miniz\mz_zip_read_archive_data(pZip := input_pZip; file_ofs := input_file_ofs; pBuf := input_pBuf; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:251](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L251) · [miniz_zip.h:252](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)


<a id="method-capi_df964912ef8e0cf4"></a>
## `mz_zip_reader_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_end ( mz_zip_archive * pZip )
```

Ends archive reading, freeing all allocations, and closing the input archive file if mz_zip_reader_init_file() was used.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_end(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:232](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L232) · [miniz_zip.h:233](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)


<a id="method-capi_0a7e6b12cbd734fc"></a>
## `mz_zip_reader_extract_file_iter_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_file_iter_new ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Native result:** `mz_zip_reader_extract_iter_state *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_iter_new(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:313](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c403419bfe8ba2d"></a>
## `mz_zip_reader_extract_file_to_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `pCallback` | `mz_file_write_func` | Parameter of the source C declaration. |
| `pOpaque` | `void *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_callback ( mz_zip_archive * pZip , const char * pFilename , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_callback(pZip := input_pZip; pFilename := input_pFilename; pCallback := input_pCallback; pOpaque := input_pOpaque; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:309](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_274a0399d14e2618"></a>
## `mz_zip_reader_extract_file_to_cfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_filename` | `const char *` | Parameter of the source C declaration. |
| `pFile` | `MZ_FILE *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_cfile ( mz_zip_archive * pZip , const char * pArchive_filename , MZ_FILE * pFile , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_cfile(pZip := input_pZip; pArchive_filename := input_pArchive_filename; pFile := input_pFile; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:325](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0ba2680377fa30b"></a>
## `mz_zip_reader_extract_file_to_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_filename` | `const char *` | Parameter of the source C declaration. |
| `pDst_filename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_file ( mz_zip_archive * pZip , const char * pArchive_filename , const char * pDst_filename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_file(pZip := input_pZip; pArchive_filename := input_pArchive_filename; pDst_filename := input_pDst_filename; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:321](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_256f055ca4bbe4ac"></a>
## `mz_zip_reader_extract_file_to_heap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `pSize` | `size_t *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * mz_zip_reader_extract_file_to_heap ( mz_zip_archive * pZip , const char * pFilename , size_t * pSize , mz_uint flags )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_heap(pZip := input_pZip; pFilename := input_pFilename; pSize := input_pSize; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:305](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d66a0a92147ec435"></a>
## `mz_zip_reader_extract_file_to_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem(pZip := input_pZip; pFilename := input_pFilename; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:299](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bfd2ca7927e2929"></a>
## `mz_zip_reader_extract_file_to_mem_no_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `pUser_read_buf` | `void *` | Parameter of the source C declaration. |
| `user_read_buf_size` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem_no_alloc ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(pZip := input_pZip; pFilename := input_pFilename; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags; pUser_read_buf := input_pUser_read_buf; user_read_buf_size := input_user_read_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:295](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e1886203588749f"></a>
## `mz_zip_reader_extract_iter_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pState` | `mz_zip_reader_extract_iter_state *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_iter_free ( mz_zip_reader_extract_iter_state * pState )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_iter_free(pState := input_pState)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:315](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_787cc5e02ce1c355"></a>
## `mz_zip_reader_extract_iter_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_iter_new ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )
```

Extract a file iteratively

**Native result:** `mz_zip_reader_extract_iter_state *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_iter_new(pZip := input_pZip; file_index := input_file_index; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:311](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L311) · [miniz_zip.h:312](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)


<a id="method-capi_0ea483ef97211220"></a>
## `mz_zip_reader_extract_iter_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pState` | `mz_zip_reader_extract_iter_state *` | Parameter of the source C declaration. |
| `pvBuf` | `void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT size_t mz_zip_reader_extract_iter_read ( mz_zip_reader_extract_iter_state * pState , void * pvBuf , size_t buf_size )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_iter_read(pState := input_pState; pvBuf := input_pvBuf; buf_size := input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:314](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a70757ed9760c2f4"></a>
## `mz_zip_reader_extract_to_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pCallback` | `mz_file_write_func` | Parameter of the source C declaration. |
| `pOpaque` | `void *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_callback ( mz_zip_archive * pZip , mz_uint file_index , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

Extracts a archive file using a callback function to output the file's data.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_to_callback(pZip := input_pZip; file_index := input_file_index; pCallback := input_pCallback; pOpaque := input_pOpaque; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:307](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L307) · [miniz_zip.h:308](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)


<a id="method-capi_c50dc4a3c9cd1dc9"></a>
## `mz_zip_reader_extract_to_cfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `File` | `MZ_FILE *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_cfile ( mz_zip_archive * pZip , mz_uint file_index , MZ_FILE * File , mz_uint flags )
```

Extracts a archive file starting at the current position in the destination FILE stream.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_to_cfile(pZip := input_pZip; file_index := input_file_index; File := input_File; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:323](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L323) · [miniz_zip.h:324](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)


<a id="method-capi_1ef9142980cb1ef6"></a>
## `mz_zip_reader_extract_to_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pDst_filename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_file ( mz_zip_archive * pZip , mz_uint file_index , const char * pDst_filename , mz_uint flags )
```

This function only extracts files, not archive directory records.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_to_file(pZip := input_pZip; file_index := input_file_index; pDst_filename := input_pDst_filename; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:319](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L319) · [miniz_zip.h:320](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)


<a id="method-capi_b6d82fc62d83f0ad"></a>
## `mz_zip_reader_extract_to_heap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pSize` | `size_t *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * mz_zip_reader_extract_to_heap ( mz_zip_archive * pZip , mz_uint file_index , size_t * pSize , mz_uint flags )
```

Returns NULL and sets the last error on failure.

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_to_heap(pZip := input_pZip; file_index := input_file_index; pSize := input_pSize; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:303](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L303) · [miniz_zip.h:304](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)


<a id="method-capi_5f7cff571d993140"></a>
## `mz_zip_reader_extract_to_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pBuf` | `void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags )
```

Extracts a archive file to a memory buffer.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem(pZip := input_pZip; file_index := input_file_index; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:297](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L297) · [miniz_zip.h:298](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)


<a id="method-capi_4557f8f117573eef"></a>
## `mz_zip_reader_extract_to_mem_no_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pBuf` | `void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `pUser_read_buf` | `void *` | Parameter of the source C declaration. |
| `user_read_buf_size` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem_no_alloc ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )
```

There must be at least enough room on the stack to store the inflator's state (~34KB or so).

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(pZip := input_pZip; file_index := input_file_index; pBuf := input_pBuf; buf_size := input_buf_size; flags := input_flags; pUser_read_buf := input_pUser_read_buf; user_read_buf_size := input_user_read_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:293](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L293) · [miniz_zip.h:294](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)


<a id="method-capi_4eb6730c2964e017"></a>
## `mz_zip_reader_file_stat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pStat` | `mz_zip_archive_file_stat *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_file_stat ( mz_zip_archive * pZip , mz_uint file_index , mz_zip_archive_file_stat * pStat )
```

Returns detailed information about an archive file entry.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_file_stat(pZip := input_pZip; file_index := input_file_index; pStat := input_pStat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:281](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L281) · [miniz_zip.h:282](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)


<a id="method-capi_50d8d4d64180a519"></a>
## `mz_zip_reader_get_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `pFilename` | `char *` | Parameter of the source C declaration. |
| `filename_buf_size` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_filename ( mz_zip_archive * pZip , mz_uint file_index , char * pFilename , mz_uint filename_buf_size )
```

Returns the number of bytes written to pFilename, or if filename_buf_size is 0 this function returns the number of bytes needed to fully store the filename.

**Native result:** `mz_uint`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_get_filename(pZip := input_pZip; file_index := input_file_index; pFilename := input_pFilename; filename_buf_size := input_filename_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:272](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L272) · [miniz_zip.h:273](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)


<a id="method-capi_e7b8bf4625e1259b"></a>
## `mz_zip_reader_get_num_files`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_num_files ( mz_zip_archive * pZip )
```

Returns the total number of files in the archive.

**Native result:** `mz_uint`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_get_num_files(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:244](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L244) · [miniz_zip.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)


<a id="method-capi_e4c7bf92a2047e04"></a>
## `mz_zip_reader_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `size` | `mz_uint64` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init ( mz_zip_archive * pZip , mz_uint64 size , mz_uint flags )
```

These functions read and validate the archive's central directory.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_init(pZip := input_pZip; size := input_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:214](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L214) · [miniz_zip.h:215](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)


<a id="method-capi_7636df47a151009c"></a>
## `mz_zip_reader_init_cfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFile` | `MZ_FILE *` | Parameter of the source C declaration. |
| `archive_size` | `mz_uint64` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint64 archive_size , mz_uint flags )
```

The FILE will NOT be closed when mz_zip_reader_end() is called.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_init_cfile(pZip := input_pZip; pFile := input_pFile; archive_size := input_archive_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:228](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L228) · [miniz_zip.h:229](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)


<a id="method-capi_3d02419a21deb369"></a>
## `mz_zip_reader_init_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint32` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint32 flags )
```

actual_archive_size is the true total size of the archive, which may be smaller than the file's actual size on disk. If zero the entire file is treated as the archive.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_init_file(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:222](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L222) · [miniz_zip.h:223](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)


<a id="method-capi_0fa82d35d7c05e01"></a>
## `mz_zip_reader_init_file_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `file_start_ofs` | `mz_uint64` | Parameter of the source C declaration. |
| `archive_size` | `mz_uint64` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags , mz_uint64 file_start_ofs , mz_uint64 archive_size )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_init_file_v2(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags; file_start_ofs := input_file_start_ofs; archive_size := input_archive_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:224](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_292fc6aa020da570"></a>
## `mz_zip_reader_init_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pMem` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_mem ( mz_zip_archive * pZip , const void * pMem , size_t size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_init_mem(pZip := input_pZip; pMem := input_pMem; size := input_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:217](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32cb31bb1efc3d54"></a>
## `mz_zip_reader_is_file_a_directory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_a_directory ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE if the archive file entry is a directory entry.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_is_file_a_directory(pZip := input_pZip; file_index := input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:262](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L262) · [miniz_zip.h:263](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)


<a id="method-capi_68da552852528ac2"></a>
## `mz_zip_reader_is_file_encrypted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_encrypted ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE if the file is encrypted/strong encrypted.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_is_file_encrypted(pZip := input_pZip; file_index := input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:265](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L265) · [miniz_zip.h:266](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)


<a id="method-capi_cb8be476965a67ec"></a>
## `mz_zip_reader_is_file_supported`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_supported ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE if the compression method is supported, and the file is not encrypted, and the file is not a compressed patch file.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_is_file_supported(pZip := input_pZip; file_index := input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:268](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L268) · [miniz_zip.h:269](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)


<a id="method-capi_84c7483c28731ef1"></a>
## `mz_zip_reader_locate_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pName` | `const char *` | Parameter of the source C declaration. |
| `pComment` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int mz_zip_reader_locate_file ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags )
```

Returns -1 if the file cannot be found.

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_locate_file(pZip := input_pZip; pName := input_pName; pComment := input_pComment; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:277](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L277) · [miniz_zip.h:278](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)


<a id="method-capi_f4f78a04726e62a3"></a>
## `mz_zip_reader_locate_file_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pName` | `const char *` | Parameter of the source C declaration. |
| `pComment` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `file_index` | `mz_uint32 *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_reader_locate_file_v2 ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags , mz_uint32 * file_index )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_reader_locate_file_v2(pZip := input_pZip; pName := input_pName; pComment := input_pComment; flags := input_flags; file_index := input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:279](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77f6932b6bb735b5"></a>
## `mz_zip_set_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `err_num` | `mz_zip_error` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_zip_error mz_zip_set_last_error ( mz_zip_archive * pZip , mz_zip_error err_num )
```

Note that the m_last_error functionality is not thread safe.

**Native result:** `mz_zip_error`.

**Call shape:**

```lm2
archive\miniz\mz_zip_set_last_error(pZip := input_pZip; err_num := input_err_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:255](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L255) · [miniz_zip.h:256](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)


<a id="method-capi_f8fbc6c1d3c1e544"></a>
## `mz_zip_validate_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_validate_archive ( mz_zip_archive * pZip , mz_uint flags )
```

Validates an entire archive by calling mz_zip_validate_file() on each file.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_validate_archive(pZip := input_pZip; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:343](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L343) · [miniz_zip.h:344](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)


<a id="method-capi_40fd7c8600304036"></a>
## `mz_zip_validate_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `file_index` | `mz_uint` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )
```

It also validates that each file can be successfully uncompressed unless the MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY is specified.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_validate_file(pZip := input_pZip; file_index := input_file_index; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:340](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L340) · [miniz_zip.h:341](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)


<a id="method-capi_2b04a0b726419578"></a>
## `mz_zip_validate_file_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `pErr` | `mz_zip_error *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file_archive ( const char * pFilename , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_validate_file_archive(pFilename := input_pFilename; flags := input_flags; pErr := input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:349](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6149d9992cf253b7"></a>
## `mz_zip_validate_mem_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMem` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |
| `pErr` | `mz_zip_error *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_validate_mem_archive ( const void * pMem , size_t size , mz_uint flags , mz_zip_error * pErr )
```

Misc utils/helpers, valid for ZIP reading or writing

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_validate_mem_archive(pMem := input_pMem; size := input_size; flags := input_flags; pErr := input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:346](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L346) · [miniz_zip.h:347](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)


<a id="method-capi_4b395dcb01a81447"></a>
## `mz_zip_writer_add_cfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pSrc_file` | `MZ_FILE *` | Parameter of the source C declaration. |
| `max_size` | `mz_uint64` | Parameter of the source C declaration. |
| `pFile_time` | `const MZ_TIME_T *` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |
| `user_extra_data_local` | `const char *` | Parameter of the source C declaration. |
| `user_extra_data_local_len` | `mz_uint` | Parameter of the source C declaration. |
| `user_extra_data_central` | `const char *` | Parameter of the source C declaration. |
| `user_extra_data_central_len` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_cfile ( mz_zip_archive * pZip , const char * pArchive_name , MZ_FILE * pSrc_file , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

Like mz_zip_writer_add_file(), except the file data is read from the specified FILE stream.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_cfile(pZip := input_pZip; pArchive_name := input_pArchive_name; pSrc_file := input_pSrc_file; max_size := input_max_size; pFile_time := input_pFile_time; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; user_extra_data_local := input_user_extra_data_local; user_extra_data_local_len := input_user_extra_data_local_len; user_extra_data_central := input_user_extra_data_central; user_extra_data_central_len := input_user_extra_data_central_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:408](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L408) · [miniz_zip.h:409](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)


<a id="method-capi_9c7988bc4af24edd"></a>
## `mz_zip_writer_add_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pSrc_filename` | `const char *` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_file ( mz_zip_archive * pZip , const char * pArchive_name , const char * pSrc_filename , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_file(pZip := input_pZip; pArchive_name := input_pArchive_name; pSrc_filename := input_pSrc_filename; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L405) · [miniz_zip.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406)


<a id="method-capi_f8f87816cfd0bfa6"></a>
## `mz_zip_writer_add_from_zip_reader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pSource_zip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `src_file_index` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_from_zip_reader ( mz_zip_archive * pZip , mz_zip_archive * pSource_zip , mz_uint src_file_index )
```

This function fully clones the source file's compressed data (no recompression), along with its full filename, extra data (it may add or modify the zip64 local header extra data field), and the optional descriptor following the compressed data.

TODO: This func is now pretty freakin complex due to zip64, split it up?

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_from_zip_reader(pZip := input_pZip; pSource_zip := input_pSource_zip; src_file_index := input_src_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.c:4043](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4043) · [miniz_zip.h:415](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L415) · [miniz_zip.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L416)


<a id="method-capi_ad54bcfb5a8e1925"></a>
## `mz_zip_writer_add_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `const void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , mz_uint level_and_flags )
```

level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

TODO: pArchive_name is a terrible name here!

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_mem(pZip := input_pZip; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; level_and_flags := input_level_and_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.c:3080](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L3080) · [miniz_zip.h:385](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L385) · [miniz_zip.h:386](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L386)


<a id="method-capi_ef1b429c0f61b7f1"></a>
## `mz_zip_writer_add_mem_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `const void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |
| `uncomp_size` | `mz_uint64` | Parameter of the source C declaration. |
| `uncomp_crc32` | `mz_uint32` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 )
```

uncomp_size/uncomp_crc32 are only used if the MZ_ZIP_FLAG_COMPRESSED_DATA flag is specified.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex(pZip := input_pZip; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; uncomp_size := input_uncomp_size; uncomp_crc32 := input_uncomp_crc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L389) · [miniz_zip.h:390](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)


<a id="method-capi_c56c3269c554a3e3"></a>
## `mz_zip_writer_add_mem_ex_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `pBuf` | `const void *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |
| `uncomp_size` | `mz_uint64` | Parameter of the source C declaration. |
| `uncomp_crc32` | `mz_uint32` | Parameter of the source C declaration. |
| `last_modified` | `MZ_TIME_T *` | Parameter of the source C declaration. |
| `user_extra_data_local` | `const char *` | Parameter of the source C declaration. |
| `user_extra_data_local_len` | `mz_uint` | Parameter of the source C declaration. |
| `user_extra_data_central` | `const char *` | Parameter of the source C declaration. |
| `user_extra_data_central_len` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex_v2 ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 , MZ_TIME_T * last_modified , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex_v2(pZip := input_pZip; pArchive_name := input_pArchive_name; pBuf := input_pBuf; buf_size := input_buf_size; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; uncomp_size := input_uncomp_size; uncomp_crc32 := input_uncomp_crc32; last_modified := input_last_modified; user_extra_data_local := input_user_extra_data_local; user_extra_data_local_len := input_user_extra_data_local_len; user_extra_data_central := input_user_extra_data_central; user_extra_data_central_len := input_user_extra_data_central_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:393](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc9aa06dd54011f6"></a>
## `mz_zip_writer_add_read_buf_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pArchive_name` | `const char *` | Parameter of the source C declaration. |
| `read_callback` | `mz_file_read_func` | Parameter of the source C declaration. |
| `callback_opaque` | `void *` | Parameter of the source C declaration. |
| `max_size` | `mz_uint64` | Parameter of the source C declaration. |
| `pFile_time` | `const MZ_TIME_T *` | Parameter of the source C declaration. |
| `pComment` | `const void *` | Parameter of the source C declaration. |
| `comment_size` | `mz_uint16` | Parameter of the source C declaration. |
| `level_and_flags` | `mz_uint` | Parameter of the source C declaration. |
| `user_extra_data_local` | `const char *` | Parameter of the source C declaration. |
| `user_extra_data_local_len` | `mz_uint` | Parameter of the source C declaration. |
| `user_extra_data_central` | `const char *` | Parameter of the source C declaration. |
| `user_extra_data_central_len` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_read_buf_callback ( mz_zip_archive * pZip , const char * pArchive_name , mz_file_read_func read_callback , void * callback_opaque , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

File data is supplied via a read callback function. User mz_zip_writer_add_(c)file to add a file directly.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_add_read_buf_callback(pZip := input_pZip; pArchive_name := input_pArchive_name; read_callback := input_read_callback; callback_opaque := input_callback_opaque; max_size := input_max_size; pFile_time := input_pFile_time; pComment := input_pComment; comment_size := input_comment_size; level_and_flags := input_level_and_flags; user_extra_data_local := input_user_extra_data_local; user_extra_data_local_len := input_user_extra_data_local_len; user_extra_data_central := input_user_extra_data_central; user_extra_data_central_len := input_user_extra_data_central_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L398) · [miniz_zip.h:399](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)


<a id="method-capi_20b479f72a9b9e72"></a>
## `mz_zip_writer_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_end ( mz_zip_archive * pZip )
```

Note for the archive to be valid, it *must* have been finalized before ending (this function will not do it for you).

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_end(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:428](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L428) · [miniz_zip.h:429](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)


<a id="method-capi_70e24b1555acbb44"></a>
## `mz_zip_writer_finalize_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_archive ( mz_zip_archive * pZip )
```

An archive must be manually finalized by calling this function for it to be valid.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_finalize_archive(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L420) · [miniz_zip.h:421](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)


<a id="method-capi_9aa063607a9573ca"></a>
## `mz_zip_writer_finalize_heap_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `ppBuf` | `void * *` | Parameter of the source C declaration. |
| `pSize` | `size_t *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_heap_archive ( mz_zip_archive * pZip , void * * ppBuf , size_t * pSize )
```

The heap block will be allocated using the mz_zip_archive's alloc/realloc callbacks.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_finalize_heap_archive(pZip := input_pZip; ppBuf := input_ppBuf; pSize := input_pSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:424](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L424) · [miniz_zip.h:425](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)


<a id="method-capi_5d3c30f1d34ec896"></a>
## `mz_zip_writer_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `existing_size` | `mz_uint64` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init ( mz_zip_archive * pZip , mz_uint64 existing_size )
```

The output is streamable, i.e. file_ofs in mz_file_write_func always increases only by n

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init(pZip := input_pZip; existing_size := input_existing_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:361](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L361) · [miniz_zip.h:362](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)


<a id="method-capi_d3f3879afaa98d9e"></a>
## `mz_zip_writer_init_cfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFile` | `MZ_FILE *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_cfile(pZip := input_pZip; pFile := input_pFile; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:371](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67c431d4531c4df0"></a>
## `mz_zip_writer_init_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `size_to_reserve_at_beginning` | `mz_uint64` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_file(pZip := input_pZip; pFilename := input_pFilename; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:369](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99d878f08204a54f"></a>
## `mz_zip_writer_init_file_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `size_to_reserve_at_beginning` | `mz_uint64` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_file_v2(pZip := input_pZip; pFilename := input_pFilename; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:370](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5809562365996a8"></a>
## `mz_zip_writer_init_from_reader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader ( mz_zip_archive * pZip , const char * pFilename )
```

the archive is finalized the file's central directory will be hosed.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_from_reader(pZip := input_pZip; pFilename := input_pFilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:379](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L379) · [miniz_zip.h:380](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)


<a id="method-capi_f3820213b9243617"></a>
## `mz_zip_writer_init_from_reader_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `pFilename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_from_reader_v2(pZip := input_pZip; pFilename := input_pFilename; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:381](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea7a21b05a1a8db5"></a>
## `mz_zip_writer_init_heap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `size_to_reserve_at_beginning` | `size_t` | Parameter of the source C declaration. |
| `initial_allocation_size` | `size_t` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_heap ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_heap(pZip := input_pZip; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning; initial_allocation_size := input_initial_allocation_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:365](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d44c78959e5cd605"></a>
## `mz_zip_writer_init_heap_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `size_to_reserve_at_beginning` | `size_t` | Parameter of the source C declaration. |
| `initial_allocation_size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_heap_v2 ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_heap_v2(pZip := input_pZip; size_to_reserve_at_beginning := input_size_to_reserve_at_beginning; initial_allocation_size := input_initial_allocation_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db91236935cc660b"></a>
## `mz_zip_writer_init_v2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |
| `existing_size` | `mz_uint64` | Parameter of the source C declaration. |
| `flags` | `mz_uint` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_v2 ( mz_zip_archive * pZip , mz_uint64 existing_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\mz_zip_writer_init_v2(pZip := input_pZip; existing_size := input_existing_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:363](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0719b95f14a76238"></a>
## `mz_zip_zero_struct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pZip` | `mz_zip_archive *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void mz_zip_zero_struct ( mz_zip_archive * pZip )
```

Important: This must be done before passing the struct to any mz_zip functions.

**Native result:** `void`.

**Call shape:**

```lm2
archive\miniz\mz_zip_zero_struct(pZip := input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_zip.h:238](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L238) · [miniz_zip.h:239](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)


<a id="method-capi_0b5571d1266fa001"></a>
## `tdefl_compress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `tdefl_compressor *` | Parameter of the source C declaration. |
| `pIn_buf` | `const void *` | Parameter of the source C declaration. |
| `pIn_buf_size` | `size_t *` | Parameter of the source C declaration. |
| `pOut_buf` | `void *` | Parameter of the source C declaration. |
| `pOut_buf_size` | `size_t *` | Parameter of the source C declaration. |
| `flush` | `tdefl_flush` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT tdefl_status tdefl_compress ( tdefl_compressor * d , const void * pIn_buf , size_t * pIn_buf_size , void * pOut_buf , size_t * pOut_buf_size , tdefl_flush flush )
```

Compresses a block of data, consuming as much of the specified input buffer as possible, and writing as much compressed data to the specified output buffer as possible.

**Native result:** `tdefl_status`.

**Call shape:**

```lm2
archive\miniz\tdefl_compress(d := input_d; pIn_buf := input_pIn_buf; pIn_buf_size := input_pIn_buf_size; pOut_buf := input_pOut_buf; pOut_buf_size := input_pOut_buf_size; flush := input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:171](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L171) · [miniz_tdef.h:172](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L172)


<a id="method-capi_d0fc3ca227724ffa"></a>
## `tdefl_compress_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `tdefl_compressor *` | Parameter of the source C declaration. |
| `pIn_buf` | `const void *` | Parameter of the source C declaration. |
| `in_buf_size` | `size_t` | Parameter of the source C declaration. |
| `flush` | `tdefl_flush` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT tdefl_status tdefl_compress_buffer ( tdefl_compressor * d , const void * pIn_buf , size_t in_buf_size , tdefl_flush flush )
```

tdefl_compress_buffer() always consumes the entire input buffer.

**Native result:** `tdefl_status`.

**Call shape:**

```lm2
archive\miniz\tdefl_compress_buffer(d := input_d; pIn_buf := input_pIn_buf; in_buf_size := input_in_buf_size; flush := input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:175](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L175) · [miniz_tdef.h:176](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L176)


<a id="method-capi_62a1477e58e0e8d6"></a>
## `tdefl_compress_mem_to_heap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pSrc_buf` | `const void *` | Parameter of the source C declaration. |
| `src_buf_len` | `size_t` | Parameter of the source C declaration. |
| `pOut_len` | `size_t *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * tdefl_compress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

The caller must free() the returned block when it's no longer needed.

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\tdefl_compress_mem_to_heap(pSrc_buf := input_pSrc_buf; src_buf_len := input_src_buf_len; pOut_len := input_pOut_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:55](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L55) · [miniz_tdef.h:56](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L56)


<a id="method-capi_ac070b74ea31a6c0"></a>
## `tdefl_compress_mem_to_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut_buf` | `void *` | Parameter of the source C declaration. |
| `out_buf_len` | `size_t` | Parameter of the source C declaration. |
| `pSrc_buf` | `const void *` | Parameter of the source C declaration. |
| `src_buf_len` | `size_t` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT size_t tdefl_compress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

Returns 0 on failure.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\miniz\tdefl_compress_mem_to_mem(pOut_buf := input_pOut_buf; out_buf_len := input_out_buf_len; pSrc_buf := input_pSrc_buf; src_buf_len := input_src_buf_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:59](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L59) · [miniz_tdef.h:60](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L60)


<a id="method-capi_f3be2dd189ecc18e"></a>
## `tdefl_compress_mem_to_output`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pBuf` | `const void *` | Parameter of the source C declaration. |
| `buf_len` | `size_t` | Parameter of the source C declaration. |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Parameter of the source C declaration. |
| `pPut_buf_user` | `void *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_bool tdefl_compress_mem_to_output ( const void * pBuf , size_t buf_len , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

tdefl_compress_mem_to_output() compresses a block to an output stream. The above helpers use this function internally.

**Native result:** `mz_bool`.

**Call shape:**

```lm2
archive\miniz\tdefl_compress_mem_to_output(pBuf := input_pBuf; buf_len := input_buf_len; pPut_buf_func := input_pPut_buf_func; pPut_buf_user := input_pPut_buf_user; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:78](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L78) · [miniz_tdef.h:79](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L79)


<a id="method-capi_3322e95e25579dd6"></a>
## `tdefl_compressor_alloc`

### Arguments

No arguments.

```c
MINIZ_EXPORT tdefl_compressor * tdefl_compressor_alloc ( void )
```

structure size and allocation mechanism.

**Native result:** `tdefl_compressor *`.

**Call shape:**

```lm2
archive\miniz\tdefl_compressor_alloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [miniz_tdef.h:190](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L190) · [miniz_tdef.h:191](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L191)


<a id="method-capi_ee4ddda6c61f487b"></a>
## `tdefl_compressor_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pComp` | `tdefl_compressor *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void tdefl_compressor_free ( tdefl_compressor * pComp )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\miniz\tdefl_compressor_free(pComp := input_pComp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:192](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L192)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe101b284fd175d5"></a>
## `tdefl_create_comp_flags_from_zip_params`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `level` | `int` | Parameter of the source C declaration. |
| `window_bits` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_uint tdefl_create_comp_flags_from_zip_params ( int level , int window_bits , int strategy )
```

strategy may be either MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, or MZ_FIXED

level may actually range from [0,10] (10 is a "hidden" max level, where we want a bit more compression and it's fine if throughput to fall off a cliff on some files).

**Native result:** `mz_uint`.

**Call shape:**

```lm2
archive\miniz\tdefl_create_comp_flags_from_zip_params(level := input_level; window_bits := input_window_bits; strategy := input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.c:1461](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1461) · [miniz_tdef.h:184](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L184) · [miniz_tdef.h:185](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L185)


<a id="method-capi_f35053ed03415d0f"></a>
## `tdefl_get_adler32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `tdefl_compressor *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT mz_uint32 tdefl_get_adler32 ( tdefl_compressor * d )
```

**Native result:** `mz_uint32`.

**Call shape:**

```lm2
archive\miniz\tdefl_get_adler32(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb94c40d311a2973"></a>
## `tdefl_get_prev_return_status`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `tdefl_compressor *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT tdefl_status tdefl_get_prev_return_status ( tdefl_compressor * d )
```

**Native result:** `tdefl_status`.

**Call shape:**

```lm2
archive\miniz\tdefl_get_prev_return_status(d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:178](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L178)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50d50212ecf3a801"></a>
## `tdefl_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `tdefl_compressor *` | Parameter of the source C declaration. |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Parameter of the source C declaration. |
| `pPut_buf_user` | `void *` | Parameter of the source C declaration. |
| `flags` | `int` | See the above enums (TDEFL_HUFFMAN_ONLY, TDEFL_WRITE_ZLIB_HEADER, etc.) |

```c
MINIZ_EXPORT tdefl_status tdefl_init ( tdefl_compressor * d , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Native result:** `tdefl_status`.

**Call shape:**

```lm2
archive\miniz\tdefl_init(d := input_d; pPut_buf_func := input_pPut_buf_func; pPut_buf_user := input_pPut_buf_user; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:168](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L168) · [miniz_tdef.h:169](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L169)


<a id="method-capi_8874763e3c9bfeae"></a>
## `tdefl_write_image_to_png_file_in_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pImage` | `const void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `num_chans` | `int` | Parameter of the source C declaration. |
| `pLen_out` | `size_t *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out )
```

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory(pImage := input_pImage; w := input_w; h := input_h; num_chans := input_num_chans; pLen_out := input_pLen_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.h:73](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb266e447308f882"></a>
## `tdefl_write_image_to_png_file_in_memory_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pImage` | `const void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `num_chans` | `int` | Parameter of the source C declaration. |
| `pLen_out` | `size_t *` | Parameter of the source C declaration. |
| `level` | `mz_uint` | Parameter of the source C declaration. |
| `flip` | `mz_bool` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory_ex ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out , mz_uint level , mz_bool flip )
```

The caller must mz_free() the returned heap block (which will typically be larger than *pLen_out) when it's no longer needed.

Simple PNG writer function by Alex Evans, 2011. Released into the public domain: https://gist.github.com/908299, more context at
http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.
This is actually a modification of Alex's original code so PNG files generated by this function pass pngcheck.

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(pImage := input_pImage; w := input_w; h := input_h; num_chans := input_num_chans; pLen_out := input_pLen_out; level := input_level; flip := input_flip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tdef.c:1487](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1487) · [miniz_tdef.h:71](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L71) · [miniz_tdef.h:72](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L72)


<a id="method-capi_226335b40e2a1184"></a>
## `tinfl_decompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `tinfl_decompressor *` | Parameter of the source C declaration. |
| `pIn_buf_next` | `const mz_uint8 *` | Parameter of the source C declaration. |
| `pIn_buf_size` | `size_t *` | Parameter of the source C declaration. |
| `pOut_buf_start` | `mz_uint8 *` | Parameter of the source C declaration. |
| `pOut_buf_next` | `mz_uint8 *` | Parameter of the source C declaration. |
| `pOut_buf_size` | `size_t *` | Parameter of the source C declaration. |
| `decomp_flags` | `const mz_uint32` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT tinfl_status tinfl_decompress ( tinfl_decompressor * r , const mz_uint8 * pIn_buf_next , size_t * pIn_buf_size , mz_uint8 * pOut_buf_start , mz_uint8 * pOut_buf_next , size_t * pOut_buf_size , const mz_uint32 decomp_flags )
```

This is a universal API, i.e. it can be used as a building block to build any desired higher level decompression API. In the limit case, it can be called once per every byte input or output.

**Native result:** `tinfl_status`.

**Call shape:**

```lm2
archive\miniz\tinfl_decompress(r := input_r; pIn_buf_next := input_pIn_buf_next; pIn_buf_size := input_pIn_buf_size; pOut_buf_start := input_pOut_buf_start; pOut_buf_next := input_pOut_buf_next; pOut_buf_size := input_pOut_buf_size; decomp_flags := input_decomp_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tinfl.h:103](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L103) · [miniz_tinfl.h:104](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L104)


<a id="method-capi_b0f0f190f13e9c21"></a>
## `tinfl_decompress_mem_to_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pIn_buf` | `const void *` | Parameter of the source C declaration. |
| `pIn_buf_size` | `size_t *` | Parameter of the source C declaration. |
| `pPut_buf_func` | `tinfl_put_buf_func_ptr` | Parameter of the source C declaration. |
| `pPut_buf_user` | `void *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT int tinfl_decompress_mem_to_callback ( const void * pIn_buf , size_t * pIn_buf_size , tinfl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\tinfl_decompress_mem_to_callback(pIn_buf := input_pIn_buf; pIn_buf_size := input_pIn_buf_size; pPut_buf_func := input_pPut_buf_func; pPut_buf_user := input_pPut_buf_user; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tinfl.h:42](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09ce39c7fe43d743"></a>
## `tinfl_decompress_mem_to_heap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pSrc_buf` | `const void *` | Parameter of the source C declaration. |
| `src_buf_len` | `size_t` | Parameter of the source C declaration. |
| `pOut_len` | `size_t *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void * tinfl_decompress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

The caller must call mz_free() on the returned block when it's no longer needed.

Higher level helper functions.

**Native result:** `void *`.

**Call shape:**

```lm2
archive\miniz\tinfl_decompress_mem_to_heap(pSrc_buf := input_pSrc_buf; src_buf_len := input_src_buf_len; pOut_len := input_pOut_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tinfl.c:681](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.c#L681) · [miniz_tinfl.h:31](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L31) · [miniz_tinfl.h:32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L32)


<a id="method-capi_5dc36e2519671f9d"></a>
## `tinfl_decompress_mem_to_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut_buf` | `void *` | Parameter of the source C declaration. |
| `out_buf_len` | `size_t` | Parameter of the source C declaration. |
| `pSrc_buf` | `const void *` | Parameter of the source C declaration. |
| `src_buf_len` | `size_t` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT size_t tinfl_decompress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

Returns TINFL_DECOMPRESS_MEM_TO_MEM_FAILED on failure, or the number of bytes written on success.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\miniz\tinfl_decompress_mem_to_mem(pOut_buf := input_pOut_buf; out_buf_len := input_out_buf_len; pSrc_buf := input_pSrc_buf; src_buf_len := input_src_buf_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tinfl.h:35](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L35) · [miniz_tinfl.h:37](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L37)


<a id="method-capi_1e8a58f36d12c21b"></a>
## `tinfl_decompressor_alloc`

### Arguments

No arguments.

```c
MINIZ_EXPORT tinfl_decompressor * tinfl_decompressor_alloc ( void )
```

structure size and allocation mechanism.

**Native result:** `tinfl_decompressor *`.

**Call shape:**

```lm2
archive\miniz\tinfl_decompressor_alloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [miniz_tinfl.h:50](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L50) · [miniz_tinfl.h:51](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L51)


<a id="method-capi_c8dfb5b4d6412cfc"></a>
## `tinfl_decompressor_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDecomp` | `tinfl_decompressor *` | Parameter of the source C declaration. |

```c
MINIZ_EXPORT void tinfl_decompressor_free ( tinfl_decompressor * pDecomp )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\miniz\tinfl_decompressor_free(pDecomp := input_pDecomp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz_tinfl.h:52](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_604230d50754f693"></a>
## `uncompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `source_len` | `mz_ulong` | Parameter of the source C declaration. |

```c
static int uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\uncompress(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; source_len := input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:567](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L567)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33dafdf976016d37"></a>
## `uncompress2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pDest` | `unsigned char *` | Parameter of the source C declaration. |
| `pDest_len` | `mz_ulong *` | Parameter of the source C declaration. |
| `pSource` | `const unsigned char *` | Parameter of the source C declaration. |
| `pSource_len` | `mz_ulong *` | Parameter of the source C declaration. |

```c
static int uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\miniz\uncompress2(pDest := input_pDest; pDest_len := input_pDest_len; pSource := input_pSource; pSource_len := input_pSource_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:572](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L572)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60cab15d4f2f811e"></a>
## `zError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `int` | Parameter of the source C declaration. |

```c
static const char * zError ( int err )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\miniz\zError(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [miniz.h:591](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
