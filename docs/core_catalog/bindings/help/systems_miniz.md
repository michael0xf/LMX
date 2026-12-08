# systems:miniz — method reference

Pinned source version: `3.1.2`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_c59c05919ff2347f"></a>
## `adler32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `adler` | `mz_ulong` | Previous Adler-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const_uchar_ptr` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
static mz_ulong adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape [`adler32`](../archive.lm2#L8833):**

```lm2
archive\miniz\adler32(input_adler input_ptr input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583)

Source: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)


<a id="method-capi_bc952607fe3b0677"></a>
## `compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `int`.

```c
static int compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape [`compress`](../archive.lm2#L9844):**

```lm2
archive\miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526)

Source: [miniz.h:526](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: compress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L526)


<a id="method-capi_a4ba37a309eadc2d"></a>
## `compress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |

**LMX result type:** `int`.

```c
static int compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Native result:** `int`.

**Call shape [`compress2`](../archive.lm2#L9888):**

```lm2
archive\miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530)

Source: [miniz.h:530](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: compress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L530)


<a id="method-capi_176c324ae8a006ed"></a>
## `compressBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `mz_ulong`.

```c
static mz_ulong compressBound ( mz_ulong source_len )
```

**Native result:** `mz_ulong`.

**Call shape [`compressBound`](../archive.lm2#L10094):**

```lm2
archive\miniz\compressBound(input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534)

Source: [miniz.h:534](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: compressBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L534)


<a id="method-capi_d0506acf5bd86049"></a>
## `crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `mz_ulong` | Previous CRC-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const_uchar_ptr` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
static mz_ulong crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape [`crc32`](../archive.lm2#L8854):**

```lm2
archive\miniz\crc32(input_crc input_ptr input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578)

Source: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)


<a id="method-capi_c49669106104b040"></a>
## `deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | is the stream to read from and write to. You must initialize/update the next_in, avail_in, next_out, and avail_out members. flush may be MZ_NO_FLUSH, MZ_PARTIAL_FLUSH/MZ_SYNC_FLUSH, MZ_FULL_FLUSH, or MZ_FINISH. |
| `flush` | `int` | Controls continuing, flushing pending data, resetting history or finishing the compressed stream. † |

**LMX result type:** `int`.

```c
static int deflate ( mz_streamp pStream , int flush )
```

**Native result:** `int`.

**Call shape [`deflate`](../archive.lm2#L8692):**

```lm2
archive\miniz\deflate(input_pStream input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514)

Source: [miniz.h:514](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L514) · [miniz.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L514) · [miniz.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: deflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L514)


<a id="method-capi_d3d8d8ba3bad46b9"></a>
## `deflateBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `mz_ulong`.

```c
static mz_ulong deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

**Native result:** `mz_ulong`.

**Call shape [`deflateBound`](../archive.lm2#L8811):**

```lm2
archive\miniz\deflateBound(input_pStream input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522)

Source: [miniz.h:522](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: deflateBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L522)


<a id="method-capi_39dd0fd99208c9a9"></a>
## `deflateEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
static int deflateEnd ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`deflateEnd`](../archive.lm2#L9971):**

```lm2
archive\miniz\deflateEnd(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518)

Source: [miniz.h:518](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L518)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: deflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L518)


<a id="method-capi_3ee4f2b0d810cc13"></a>
## `deflateInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `level` | `int` | must be between [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. level 1 enables a specially optimized compression function that's been optimized purely for performance, not ratio. (This special func. is currently only enabled when MINIZ_USE_UNALIGNED_LOADS_AND_STORES and MINIZ_LITTLE_ENDIAN are defined.) |

**LMX result type:** `int`.

```c
static int deflateInit ( mz_streamp pStream , int level )
```

Compatiblity with zlib API. See called functions for documentation

**Native result:** `int`.

**Call shape [`deflateInit`](../archive.lm2#L8740):**

```lm2
archive\miniz\deflateInit(input_pStream input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502)

Source: [miniz.h:501](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L501) · [miniz.h:502](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L502) · [miniz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L502) · [miniz.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L359)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: deflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L502)


<a id="method-capi_4e91f329c21442f9"></a>
## `deflateInit2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |
| `method` | `int` | Compression method, which must be MZ_DEFLATED. † |
| `window_bits` | `int` | 15 selects a zlib header and Adler-32 footer; -15 selects a raw DEFLATE stream. † |
| `mem_level` | `int` | Compatibility setting checked to be between 1 and 9 but otherwise ignored by this miniz implementation. † |
| `strategy` | `int` | Compression strategy such as default, filtered, Huffman-only, run-length or fixed Huffman codes. † |

**LMX result type:** `int`.

```c
static int deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )
```

**Native result:** `int`.

**Call shape [`deflateInit2`](../archive.lm2#L8788):**

```lm2
archive\miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506)

Source: [miniz.h:506](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L506)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: deflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L506)


<a id="method-capi_9d26dff42507450a"></a>
## `deflateReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
static int deflateReset ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`deflateReset`](../archive.lm2#L9976):**

```lm2
archive\miniz\deflateReset(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510)

Source: [miniz.h:510](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: deflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L510)


<a id="method-capi_cd94906b923cea9d"></a>
## `inflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | is the stream to read from and write to. You must initialize/update the next_in, avail_in, next_out, and avail_out members. flush may be MZ_NO_FLUSH, MZ_SYNC_FLUSH, or MZ_FINISH. On the first call, if flush is MZ_FINISH it's assumed the input and output buffers are both sized large enough to decompress the entire stream in a single call (this is slightly faster). MZ_FINISH implies that there are no more source bytes available beside what's already in the input buffer, and that the output buffer is large enough to hold the rest of the decompressed data. |
| `flush` | `int` | Decompression mode; MZ_FINISH states that all remaining input and enough output space are supplied. † |

**LMX result type:** `int`.

```c
static int inflate ( mz_streamp pStream , int flush )
```

**Native result:** `int`.

**Call shape [`inflate`](../archive.lm2#L8703):**

```lm2
archive\miniz\inflate(input_pStream input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557)

Source: [miniz.h:557](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557) · [miniz.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L557) · [miniz.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L424)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557)


<a id="method-capi_623881289b95a8ec"></a>
## `inflateEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
static int inflateEnd ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`inflateEnd`](../archive.lm2#L9981):**

```lm2
archive\miniz\inflateEnd(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562)

Source: [miniz.h:562](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)


<a id="method-capi_3cf9c1a34b51209b"></a>
## `inflateInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
static int inflateInit ( mz_streamp pStream )
```

Compatiblity with zlib API. See called functions for documentation

**Native result:** `int`.

**Call shape [`inflateInit`](../archive.lm2#L9987):**

```lm2
archive\miniz\inflateInit(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542)

Source: [miniz.h:541](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L541) · [miniz.h:542](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)


<a id="method-capi_5b4ec32cbf080efb"></a>
## `inflateInit2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `window_bits` | `int` | 15 selects a zlib header and Adler-32 footer; -15 selects a raw DEFLATE stream. † |

**LMX result type:** `int`.

```c
static int inflateInit2 ( mz_streamp pStream , int window_bits )
```

**Native result:** `int`.

**Call shape [`inflateInit2`](../archive.lm2#L8760):**

```lm2
archive\miniz\inflateInit2(input_pStream input_window_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547)

Source: [miniz.h:547](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)


<a id="method-capi_c59fc88027dc901d"></a>
## `inflateReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
static int inflateReset ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`inflateReset`](../archive.lm2#L9992):**

```lm2
archive\miniz\inflateReset(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552)

Source: [miniz.h:552](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)


<a id="method-capi_7687a9cdfa1ee41d"></a>
## `miniz_def_alloc_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opaque` | `@` | Allocator context slot; this default allocator implementation does not use it. † |
| `items` | `size_t` | Number of elements in the requested allocation; total bytes are items multiplied by size. † |
| `size` | `size_t` | Size in bytes of each allocated element. † |

**LMX result type:** `@`.

```c
extern MINIZ_EXPORT void * miniz_def_alloc_func ( void * opaque , size_t items , size_t size )
```

**Native result:** `void *`.

**Call shape [`miniz_def_alloc_func`](../archive.lm2#L8921):**

```lm2
archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

Source: [miniz_common.h:80](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L80) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_58f211be646b16de"></a>
## `miniz_def_free_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opaque` | `@` | Allocator context slot; this default allocator implementation does not use it. † |
| `address` | `@` | Previously allocated block released by the default free implementation. † |

```c
extern MINIZ_EXPORT void miniz_def_free_func ( void * opaque , void * address )
```

**Native result:** `void`.

**Call shape [`miniz_def_free_func`](../archive.lm2#L10210):**

```lm2
archive\miniz\miniz_def_free_func(input_opaque input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-171)

Source: [miniz_common.h:81](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L81) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_0ffb49fc8737b301"></a>
## `miniz_def_realloc_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opaque` | `@` | Allocator context slot; this default allocator implementation does not use it. † |
| `address` | `@` | Existing allocation to resize, or NULL to allocate a new block. † |
| `items` | `size_t` | Number of elements in the requested allocation; total bytes are items multiplied by size. † |
| `size` | `size_t` | Size in bytes of each allocated element. † |

**LMX result type:** `@`.

```c
extern MINIZ_EXPORT void * miniz_def_realloc_func ( void * opaque , void * address , size_t items , size_t size )
```

**Native result:** `void *`.

**Call shape [`miniz_def_realloc_func`](../archive.lm2#L8878):**

```lm2
archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-176)

Source: [miniz_common.h:82](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L82) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_b8b4c65c54f7017d"></a>
## `mz_adler32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `adler` | `mz_ulong` | Previous Adler-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const_uchar_ptr` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

------------------- zlib-style API's

**Native result:** `mz_ulong`.

**Call shape [`mz_adler32`](../archive.lm2#L8841):**

```lm2
archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-40)

Source: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249) · [miniz.h:250](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)


<a id="method-capi_72023918e9f80a10"></a>
## `mz_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

Returns MZ_OK on success, or one of the error codes from mz_deflate() on failure.

**Native result:** `int`.

**Call shape [`mz_compress`](../archive.lm2#L9853):**

```lm2
archive\miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-348)

Source: [miniz.h:401](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L401) · [miniz.h:402](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L402)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_compress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L402)


<a id="method-capi_555c2ee30d704c4f"></a>
## `mz_compress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Native result:** `int`.

**Call shape [`mz_compress2`](../archive.lm2#L9897):**

```lm2
archive\miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-318)

Source: [miniz.h:403](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_compress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L403)


<a id="method-capi_f3b4f0cf04ba26ce"></a>
## `mz_compressBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_compressBound ( mz_ulong source_len )
```

mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().

**Native result:** `mz_ulong`.

**Call shape [`mz_compressBound`](../archive.lm2#L10101):**

```lm2
archive\miniz\mz_compressBound(input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-353)

Source: [miniz.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L405) · [miniz.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_compressBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L406)


<a id="method-capi_21c948acc80dbbdd"></a>
## `mz_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `mz_ulong` | Previous CRC-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const_uchar_ptr` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

**Native result:** `mz_ulong`.

**Call shape [`mz_crc32`](../archive.lm2#L8862):**

```lm2
archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [miniz.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-70) · [miniz.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-95)

Source: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)


<a id="method-capi_40d79121165e2875"></a>
## `mz_deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | is the stream to read from and write to. You must initialize/update the next_in, avail_in, next_out, and avail_out members. flush may be MZ_NO_FLUSH, MZ_PARTIAL_FLUSH/MZ_SYNC_FLUSH, MZ_FULL_FLUSH, or MZ_FINISH. |
| `flush` | `int` | Controls continuing, flushing pending data, resetting history or finishing the compressed stream. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflate ( mz_streamp pStream , int flush )
```

MZ_BUF_ERROR if no forward progress is possible because the input and/or output buffers are empty. (Fill up the input buffer or free up some output space and try again.)

**Native result:** `int`.

**Call shape [`mz_deflate`](../archive.lm2#L8713):**

```lm2
archive\miniz\mz_deflate(input_pStream input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-241)

Source: [miniz.h:388](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L388) · [miniz.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L389) · [miniz.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_deflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L389)


<a id="method-capi_05b18431bedbddd3"></a>
## `mz_deflateBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.

**Native result:** `mz_ulong`.

**Call shape [`mz_deflateBound`](../archive.lm2#L8819):**

```lm2
archive\miniz\mz_deflateBound(input_pStream input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-311)

Source: [miniz.h:397](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L397) · [miniz.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_deflateBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L398)


<a id="method-capi_fd55cfad963f3f8e"></a>
## `mz_deflateEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateEnd ( mz_streamp pStream )
```

MZ_STREAM_ERROR if the stream is bogus.

**Native result:** `int`.

**Call shape [`mz_deflateEnd`](../archive.lm2#L9998):**

```lm2
archive\miniz\mz_deflateEnd(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-299)

Source: [miniz.h:394](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L394) · [miniz.h:395](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_deflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L395)


<a id="method-capi_8b160baf0bceddbb"></a>
## `mz_deflateInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `level` | `int` | must be between [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. level 1 enables a specially optimized compression function that's been optimized purely for performance, not ratio. (This special func. is currently only enabled when MINIZ_USE_UNALIGNED_LOADS_AND_STORES and MINIZ_LITTLE_ENDIAN are defined.) |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateInit ( mz_streamp pStream , int level )
```

MZ_MEM_ERROR on out of memory.

**Native result:** `int`.

**Call shape [`mz_deflateInit`](../archive.lm2#L8749):**

```lm2
archive\miniz\mz_deflateInit(input_pStream input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-191)

Source: [miniz.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L366) · [miniz.h:367](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L367) · [miniz.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L359)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_deflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L367)


<a id="method-capi_09a1b5e3c4e812f4"></a>
## `mz_deflateInit2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |
| `method` | `int` | Compression method, which must be MZ_DEFLATED. † |
| `window_bits` | `int` | 15 selects a zlib header and Adler-32 footer; -15 selects a raw DEFLATE stream. † |
| `mem_level` | `int` | Compatibility setting checked to be between 1 and 9 but otherwise ignored by this miniz implementation. † |
| `strategy` | `int` | Compression strategy such as default, filtered, Huffman-only, run-length or fixed Huffman codes. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )
```

mem_level must be between [1, 9] (it's checked but ignored by miniz.c)

**Native result:** `int`.

**Call shape [`mz_deflateInit2`](../archive.lm2#L8799):**

```lm2
archive\miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-196)

Source: [miniz.h:373](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L373) · [miniz.h:374](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L374)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_deflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L374)


<a id="method-capi_98558f4f5728cb97"></a>
## `mz_deflateReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateReset ( mz_streamp pStream )
```

Quickly resets a compressor without having to reallocate anything. Same as calling mz_deflateEnd() followed by mz_deflateInit()/mz_deflateInit2().

**Native result:** `int`.

**Call shape [`mz_deflateReset`](../archive.lm2#L10005):**

```lm2
archive\miniz\mz_deflateReset(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-232)

Source: [miniz.h:376](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L376) · [miniz.h:377](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L377)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_deflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L377)


<a id="method-capi_4b26e7e3cf4f523a"></a>
## `mz_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Miniz/zlib-style status code to translate into an error string. † |

**LMX result type:** `const_char_ptr`.

```c
MINIZ_EXPORT const char * mz_error ( int err )
```

Returns a string description of the specified error code, or NULL if the error code is invalid.

**Native result:** `const char *`.

**Call shape [`mz_error`](../archive.lm2#L8431):**

```lm2
archive\miniz\mz_error(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-599)

Source: [miniz.h:447](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L447) · [miniz.h:448](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)


<a id="method-capi_0ec4fb639fcb5067"></a>
## `mz_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Heap block returned by a miniz allocation-based helper, released with the configured free operation. † |

```c
MINIZ_EXPORT void mz_free ( void * p )
```

mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.

**Native result:** `void`.

**Call shape [`mz_free`](../archive.lm2#L10220):**

```lm2
archive\miniz\mz_free(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-161)

Source: [miniz.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L245) · [miniz.h:246](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)


<a id="method-capi_0a7f37cc739377f8"></a>
## `mz_inflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | is the stream to read from and write to. You must initialize/update the next_in, avail_in, next_out, and avail_out members. flush may be MZ_NO_FLUSH, MZ_SYNC_FLUSH, or MZ_FINISH. On the first call, if flush is MZ_FINISH it's assumed the input and output buffers are both sized large enough to decompress the entire stream in a single call (this is slightly faster). MZ_FINISH implies that there are no more source bytes available beside what's already in the input buffer, and that the output buffer is large enough to hold the rest of the decompressed data. |
| `flush` | `int` | Decompression mode; MZ_FINISH states that all remaining input and enough output space are supplied. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflate ( mz_streamp pStream , int flush )
```

with more input data, or with more room in the output buffer (except when using single call decompression, described above).

**Native result:** `int`.

**Call shape [`mz_inflate`](../archive.lm2#L8726):**

```lm2
archive\miniz\mz_inflate(input_pStream input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-438)

Source: [miniz.h:435](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L435) · [miniz.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436) · [miniz.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L424)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)


<a id="method-capi_9709811cc931661c"></a>
## `mz_inflateEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateEnd ( mz_streamp pStream )
```

Deinitializes a decompressor.

**Native result:** `int`.

**Call shape [`mz_inflateEnd`](../archive.lm2#L10011):**

```lm2
archive\miniz\mz_inflateEnd(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-550)

Source: [miniz.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L438) · [miniz.h:439](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)


<a id="method-capi_213613305d65ad73"></a>
## `mz_inflateInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit ( mz_streamp pStream )
```

Initializes a decompressor.

**Native result:** `int`.

**Call shape [`mz_inflateInit`](../archive.lm2#L10017):**

```lm2
archive\miniz\mz_inflateInit(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-407)

Source: [miniz.h:412](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L412) · [miniz.h:413](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)


<a id="method-capi_fbbab96256893106"></a>
## `mz_inflateInit2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `window_bits` | `int` | 15 selects a zlib header and Adler-32 footer; -15 selects a raw DEFLATE stream. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit2 ( mz_streamp pStream , int window_bits )
```

window_bits must be MZ_DEFAULT_WINDOW_BITS (to parse zlib header/footer) or -MZ_DEFAULT_WINDOW_BITS (raw deflate).

**Native result:** `int`.

**Call shape [`mz_inflateInit2`](../archive.lm2#L8768):**

```lm2
archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-371)

Source: [miniz.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L416) · [miniz.h:417](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)


<a id="method-capi_6fd6c34ea861706f"></a>
## `mz_inflateReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateReset ( mz_streamp pStream )
```

Quickly resets a compressor without having to reallocate anything. Same as calling mz_inflateEnd() followed by mz_inflateInit()/mz_inflateInit2().

**Native result:** `int`.

**Call shape [`mz_inflateReset`](../archive.lm2#L10024):**

```lm2
archive\miniz\mz_inflateReset(input_pStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-412)

Source: [miniz.h:419](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L419) · [miniz.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)


<a id="method-capi_a6632eacde0ce3b4"></a>
## `mz_uncompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Compressed source size in bytes. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

Returns MZ_OK on success, or one of the error codes from mz_inflate() on failure.

**Native result:** `int`.

**Call shape [`mz_uncompress`](../archive.lm2#L9862):**

```lm2
archive\miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-592)

Source: [miniz.h:442](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L442) · [miniz.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_uncompress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L443)


<a id="method-capi_7b92bb30ed781088"></a>
## `mz_uncompress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `pSource_len` | `@mz_ulong` | Length or extent of the data referenced by `pSource`. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Native result:** `int`.

**Call shape [`mz_uncompress2`](../archive.lm2#L9913):**

```lm2
archive\miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-561)

Source: [miniz.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_uncompress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L444)


<a id="method-capi_52afddc21123888e"></a>
## `mz_version`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
MINIZ_EXPORT const char * mz_version ( void )
```

Returns the version string of miniz.c.

**Native result:** `const char *`.

**Call shape [`mz_version`](../archive.lm2#L10181):**

```lm2
archive\miniz\mz_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [miniz.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-182)

Source: [miniz.h:351](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L351) · [miniz.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_version](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)


<a id="method-capi_a41c31a5fb0745bc"></a>
## `mz_zip_add_mem_to_archive_file_in_place`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const_void_ptr` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION. |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

TODO: Perhaps add an option to leave the existing central dir in place in case the add dies? We could then truncate the file (so the old central dir would be at the end) if something goes wrong.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_add_mem_to_archive_file_in_place`](../archive.lm2#L8495):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4525)

Source: [miniz_zip.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L436) · [miniz_zip.h:437](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437) · [miniz_zip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L435)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_add_mem_to_archive_file_in_place](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437)


<a id="method-capi_aa4632b7dca09c00"></a>
## `mz_zip_add_mem_to_archive_file_in_place_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const_void_ptr` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place_v2 ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_add_mem_to_archive_file_in_place_v2`](../archive.lm2#L8519):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4530)

Source: [miniz_zip.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_add_mem_to_archive_file_in_place_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)


<a id="method-capi_099c57af46554ca3"></a>
## `mz_zip_clear_last_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_clear_last_error ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_error`.

**Call shape [`mz_zip_clear_last_error`](../archive.lm2#L10291):**

```lm2
archive\miniz\mz_zip_clear_last_error(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4704)

Source: [miniz_zip.h:258](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_clear_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)


<a id="method-capi_21edc3a5dfdb25e9"></a>
## `mz_zip_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_end ( mz_zip_archive * pZip )
```

Universal end function - calls either mz_zip_reader_end() or mz_zip_writer_end().

**Native result:** `mz_bool`.

**Call shape [`mz_zip_end`](../archive.lm2#L10231):**

```lm2
archive\miniz\mz_zip_end(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4876)

Source: [miniz_zip.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L352) · [miniz_zip.h:353](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)


<a id="method-capi_606d07360d716d0f"></a>
## `mz_zip_extract_archive_file_to_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap ( const char * pZip_filename , const char * pArchive_name , size_t * pSize , mz_uint flags )
```

Returns NULL on failure.

**Native result:** `void *`.

**Call shape [`mz_zip_extract_archive_file_to_heap`](../archive.lm2#L8536):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4662)

Source: [miniz_zip.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L443) · [miniz_zip.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_extract_archive_file_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)


<a id="method-capi_8e41cdb6c3e1f423"></a>
## `mz_zip_extract_archive_file_to_heap_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pComment` | `const_char_ptr` | Optional exact member comment used as an additional lookup condition. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap_v2 ( const char * pZip_filename , const char * pArchive_name , const char * pComment , size_t * pSize , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `void *`.

**Call shape [`mz_zip_extract_archive_file_to_heap_v2`](../archive.lm2#L8470):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4623)

Source: [miniz_zip.h:445](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_extract_archive_file_to_heap_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)


<a id="method-capi_ac5ab639c45b18fd"></a>
## `mz_zip_get_archive_file_start_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_uint64`.

```c
MINIZ_EXPORT mz_uint64 mz_zip_get_archive_file_start_offset ( mz_zip_archive * pZip )
```

**Native result:** `mz_uint64`.

**Call shape [`mz_zip_get_archive_file_start_offset`](../archive.lm2#L10277):**

```lm2
archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4828)

Source: [miniz_zip.h:248](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_archive_file_start_offset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)


<a id="method-capi_f720f9c2ca0bc019"></a>
## `mz_zip_get_archive_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_uint64`.

```c
MINIZ_EXPORT mz_uint64 mz_zip_get_archive_size ( mz_zip_archive * pZip )
```

**Native result:** `mz_uint64`.

**Call shape [`mz_zip_get_archive_size`](../archive.lm2#L10282):**

```lm2
archive\miniz\mz_zip_get_archive_size(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4821)

Source: [miniz_zip.h:247](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_archive_size](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)


<a id="method-capi_677316e56f9910b4"></a>
## `mz_zip_get_central_dir_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_get_central_dir_size ( mz_zip_archive * pZip )
```

The current max supported size is <= MZ_UINT32_MAX.

**Native result:** `size_t`.

**Call shape [`mz_zip_get_central_dir_size`](../archive.lm2#L10339):**

```lm2
archive\miniz\mz_zip_get_central_dir_size(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4808)

Source: [miniz_zip.h:289](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L289) · [miniz_zip.h:290](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_central_dir_size](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)


<a id="method-capi_3df01b7b32766438"></a>
## `mz_zip_get_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `@MZ_FILE`.

```c
MINIZ_EXPORT MZ_FILE * mz_zip_get_cfile ( mz_zip_archive * pZip )
```

**Native result:** `MZ_FILE *`.

**Call shape [`mz_zip_get_cfile`](../archive.lm2#L10329):**

```lm2
archive\miniz\mz_zip_get_cfile(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4835)

Source: [miniz_zip.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)


<a id="method-capi_6df54e900dd639c6"></a>
## `mz_zip_get_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mz_err` | `mz_zip_error` | ZIP archive error enumeration to describe as text. † |

**LMX result type:** `const_char_ptr`.

```c
MINIZ_EXPORT const char * mz_zip_get_error_string ( mz_zip_error mz_err )
```

**Native result:** `const char *`.

**Call shape [`mz_zip_get_error_string`](../archive.lm2#L10141):**

```lm2
archive\miniz\mz_zip_get_error_string(input_mz_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4722)

Source: [miniz_zip.h:260](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_error_string](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)


<a id="method-capi_ea8d3f33599b4797"></a>
## `mz_zip_get_last_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_get_last_error ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_error`.

**Call shape [`mz_zip_get_last_error`](../archive.lm2#L10296):**

```lm2
archive\miniz\mz_zip_get_last_error(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4709)

Source: [miniz_zip.h:259](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)


<a id="method-capi_c95dbd979ed5591f"></a>
## `mz_zip_get_mode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_zip_mode`.

```c
MINIZ_EXPORT mz_zip_mode mz_zip_get_mode ( mz_zip_archive * pZip )
```

------------------- Misc utils

**Native result:** `mz_zip_mode`.

**Call shape [`mz_zip_get_mode`](../archive.lm2#L10311):**

```lm2
archive\miniz\mz_zip_get_mode(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4673)

Source: [miniz_zip.c:4671](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4671) · [miniz_zip.h:241](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_mode](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)


<a id="method-capi_6d359dfce558031b"></a>
## `mz_zip_get_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_zip_type`.

```c
MINIZ_EXPORT mz_zip_type mz_zip_get_type ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_type`.

**Call shape [`mz_zip_get_type`](../archive.lm2#L10320):**

```lm2
archive\miniz\mz_zip_get_type(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4678)

Source: [miniz_zip.h:242](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_type](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)


<a id="method-capi_fc118c6b35ce121c"></a>
## `mz_zip_is_zip64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_is_zip64 ( mz_zip_archive * pZip )
```

A file is considered zip64 if it contained a zip64 end of central directory marker, or if it contained any zip64 extended file information fields in the central directory.

Note: Just because the archive is not zip64 doesn't necessarily mean it doesn't have Zip64 extended information extra field, argh.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_is_zip64`](../archive.lm2#L10238):**

```lm2
archive\miniz\mz_zip_is_zip64(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4800)

Source: [miniz_zip.c:4799](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4799) · [miniz_zip.h:285](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L285) · [miniz_zip.h:286](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L286)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_is_zip64](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L286)


<a id="method-capi_e9df8140cd0e9383"></a>
## `mz_zip_peek_last_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_peek_last_error ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_error`.

**Call shape [`mz_zip_peek_last_error`](../archive.lm2#L10301):**

```lm2
archive\miniz\mz_zip_peek_last_error(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4696)

Source: [miniz_zip.h:257](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_peek_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)


<a id="method-capi_cfe6ba38ba6a2fd1"></a>
## `mz_zip_read_archive_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_ofs` | `mz_uint64` | Byte offset within the underlying ZIP archive to read. † |
| `pBuf` | `@` | Output buffer receiving raw archive bytes, without member decompression. † |
| `n` | `size_t` | Maximum number of raw archive bytes to read. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_read_archive_data ( mz_zip_archive * pZip , mz_uint64 file_ofs , void * pBuf , size_t n )
```

Reads n bytes of raw archive data, starting at file offset file_ofs, to pBuf.

**Native result:** `size_t`.

**Call shape [`mz_zip_read_archive_data`](../archive.lm2#L9454):**

```lm2
archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4842)

Source: [miniz_zip.h:251](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L251) · [miniz_zip.h:252](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_read_archive_data](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)


<a id="method-capi_df964912ef8e0cf4"></a>
## `mz_zip_reader_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_end ( mz_zip_archive * pZip )
```

Ends archive reading, freeing all allocations, and closing the input archive file if mz_zip_reader_init_file() was used.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_end`](../archive.lm2#L10245):**

```lm2
archive\miniz\mz_zip_reader_end(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1012)

Source: [miniz_zip.h:232](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L232) · [miniz_zip.h:233](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)


<a id="method-capi_0a7e6b12cbd734fc"></a>
## `mz_zip_reader_extract_file_iter_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Name of the member selected within the ZIP archive. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@mz_zip_reader_extract_iter_state`.

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_file_iter_new ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Native result:** `mz_zip_reader_extract_iter_state *`.

**Call shape [`mz_zip_reader_extract_file_iter_new`](../archive.lm2#L9171):**

```lm2
archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2099)

Source: [miniz_zip.h:313](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_iter_new](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)


<a id="method-capi_3c403419bfe8ba2d"></a>
## `mz_zip_reader_extract_file_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Name of the member selected within the ZIP archive. † |
| `pCallback` | `mz_file_write_func` | Sink callback receiving extracted chunks with their output offset and byte count. † |
| `pOpaque` | `@` | Caller context passed unchanged to the extraction sink callback. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_callback ( mz_zip_archive * pZip , const char * pFilename , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_callback`](../archive.lm2#L9144):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1962)

Source: [miniz_zip.h:309](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)


<a id="method-capi_274a0399d14e2618"></a>
## `mz_zip_reader_extract_file_to_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_filename` | `const_char_ptr` | Name of the member to extract from the ZIP directory. † |
| `pFile` | `@MZ_FILE` | Already open C FILE stream receiving extracted member bytes. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_cfile ( mz_zip_archive * pZip , const char * pArchive_filename , MZ_FILE * pFile , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_cfile`](../archive.lm2#L9251):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2333)

Source: [miniz_zip.h:325](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)


<a id="method-capi_d0ba2680377fa30b"></a>
## `mz_zip_reader_extract_file_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_filename` | `const_char_ptr` | Name of the member to extract from the ZIP directory. † |
| `pDst_filename` | `const_char_ptr` | Filesystem destination path for the extracted member. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_file ( mz_zip_archive * pZip , const char * pArchive_filename , const char * pDst_filename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_file`](../archive.lm2#L8973):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2311)

Source: [miniz_zip.h:321](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)


<a id="method-capi_256f055ca4bbe4ac"></a>
## `mz_zip_reader_extract_file_to_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Name of the member selected within the ZIP archive. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_reader_extract_file_to_heap ( mz_zip_archive * pZip , const char * pFilename , size_t * pSize , mz_uint flags )
```

**Native result:** `void *`.

**Call shape [`mz_zip_reader_extract_file_to_heap`](../archive.lm2#L9340):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1750)

Source: [miniz_zip.h:305](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)


<a id="method-capi_d66a0a92147ec435"></a>
## `mz_zip_reader_extract_file_to_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Name of the member selected within the ZIP archive. † |
| `pBuf` | `@` | Destination memory receiving the extracted member bytes. † |
| `buf_size` | `size_t` | Capacity in bytes of the member extraction destination. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_mem`](../archive.lm2#L9302):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1709)

Source: [miniz_zip.h:299](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)


<a id="method-capi_8bfd2ca7927e2929"></a>
## `mz_zip_reader_extract_file_to_mem_no_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Name of the member selected within the ZIP archive. † |
| `pBuf` | `@` | Destination memory receiving the extracted member bytes. † |
| `buf_size` | `size_t` | Capacity in bytes of the member extraction destination. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |
| `pUser_read_buf` | `@` | Caller-supplied scratch buffer for reading compressed archive chunks during extraction. † |
| `user_read_buf_size` | `size_t` | Capacity in bytes of the caller-supplied compressed-data read buffer. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem_no_alloc ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_mem_no_alloc`](../archive.lm2#L9324):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1696)

Source: [miniz_zip.h:295](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_mem_no_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)


<a id="method-capi_1e1886203588749f"></a>
## `mz_zip_reader_extract_iter_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pState` | `@mz_zip_reader_extract_iter_state` | Incremental extraction state with current member position, inflater state and pending input/output buffers. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_iter_free ( mz_zip_reader_extract_iter_state * pState )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_iter_free`](../archive.lm2#L10358):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2228)

Source: [miniz_zip.h:315](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_iter_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)


<a id="method-capi_787cc5e02ce1c355"></a>
## `mz_zip_reader_extract_iter_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@mz_zip_reader_extract_iter_state`.

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_iter_new ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )
```

Extract a file iteratively

**Native result:** `mz_zip_reader_extract_iter_state *`.

**Call shape [`mz_zip_reader_extract_iter_new`](../archive.lm2#L9520):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1971)

Source: [miniz_zip.h:311](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L311) · [miniz_zip.h:312](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_iter_new](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)


<a id="method-capi_0ea483ef97211220"></a>
## `mz_zip_reader_extract_iter_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pState` | `@mz_zip_reader_extract_iter_state` | Incremental extraction state with current member position, inflater state and pending input/output buffers. † |
| `pvBuf` | `@` | Output buffer for the next portion of extracted member data. † |
| `buf_size` | `size_t` | Maximum number of extracted bytes to return in this call. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_reader_extract_iter_read ( mz_zip_reader_extract_iter_state * pState , void * pvBuf , size_t buf_size )
```

**Native result:** `size_t`.

**Call shape [`mz_zip_reader_extract_iter_read`](../archive.lm2#L9749):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2111)

Source: [miniz_zip.h:314](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_iter_read](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)


<a id="method-capi_a70757ed9760c2f4"></a>
## `mz_zip_reader_extract_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pCallback` | `mz_file_write_func` | Sink callback receiving extracted chunks with their output offset and byte count. † |
| `pOpaque` | `@` | Caller context passed unchanged to the extraction sink callback. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_callback ( mz_zip_archive * pZip , mz_uint file_index , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

Extracts a archive file using a callback function to output the file's data.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_callback`](../archive.lm2#L9490):**

```lm2
archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1762)

Source: [miniz_zip.h:307](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L307) · [miniz_zip.h:308](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)


<a id="method-capi_c50dc4a3c9cd1dc9"></a>
## `mz_zip_reader_extract_to_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `File` | `@MZ_FILE` | Already open C FILE stream receiving extracted member bytes. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_cfile ( mz_zip_archive * pZip , mz_uint file_index , MZ_FILE * File , mz_uint flags )
```

Extracts a archive file starting at the current position in the destination FILE stream.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_cfile`](../archive.lm2#L9537):**

```lm2
archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2320)

Source: [miniz_zip.h:323](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L323) · [miniz_zip.h:324](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)


<a id="method-capi_1ef9142980cb1ef6"></a>
## `mz_zip_reader_extract_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pDst_filename` | `const_char_ptr` | Filesystem destination path for the extracted member. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_file ( mz_zip_archive * pZip , mz_uint file_index , const char * pDst_filename , mz_uint flags )
```

This function only extracts files, not archive directory records.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_file`](../archive.lm2#L9471):**

```lm2
archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2277)

Source: [miniz_zip.h:319](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L319) · [miniz_zip.h:320](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)


<a id="method-capi_b6d82fc62d83f0ad"></a>
## `mz_zip_reader_extract_to_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_reader_extract_to_heap ( mz_zip_archive * pZip , mz_uint file_index , size_t * pSize , mz_uint flags )
```

Returns NULL and sets the last error on failure.

**Native result:** `void *`.

**Call shape [`mz_zip_reader_extract_to_heap`](../archive.lm2#L9629):**

```lm2
archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1714)

Source: [miniz_zip.h:303](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L303) · [miniz_zip.h:304](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)


<a id="method-capi_5f7cff571d993140"></a>
## `mz_zip_reader_extract_to_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pBuf` | `@` | Destination memory receiving the extracted member bytes. † |
| `buf_size` | `size_t` | Capacity in bytes of the member extraction destination. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags )
```

Extracts a archive file to a memory buffer.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_mem`](../archive.lm2#L9556):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1704)

Source: [miniz_zip.h:297](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L297) · [miniz_zip.h:298](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)


<a id="method-capi_4557f8f117573eef"></a>
## `mz_zip_reader_extract_to_mem_no_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pBuf` | `@` | Destination memory receiving the extracted member bytes. † |
| `buf_size` | `size_t` | Capacity in bytes of the member extraction destination. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |
| `pUser_read_buf` | `@` | Caller-supplied scratch buffer for reading compressed archive chunks during extraction. † |
| `user_read_buf_size` | `size_t` | Capacity in bytes of the caller-supplied compressed-data read buffer. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem_no_alloc ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )
```

There must be at least enough room on the stack to store the inflator's state (~34KB or so).

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_mem_no_alloc`](../archive.lm2#L9579):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1691)

Source: [miniz_zip.h:293](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L293) · [miniz_zip.h:294](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_mem_no_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)


<a id="method-capi_4eb6730c2964e017"></a>
## `mz_zip_reader_file_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pStat` | `@mz_zip_archive_file_stat` | Output record receiving member sizes, CRC, method, name, timestamps and central-directory metadata. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_file_stat ( mz_zip_archive * pZip , mz_uint file_index , mz_zip_archive_file_stat * pStat )
```

Returns detailed information about an archive file entry.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_file_stat`](../archive.lm2#L9612):**

```lm2
archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4871)

Source: [miniz_zip.h:281](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L281) · [miniz_zip.h:282](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_file_stat](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)


<a id="method-capi_50d8d4d64180a519"></a>
## `mz_zip_reader_get_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pFilename` | `@char` | Storage receiving the ZIP member name. † |
| `filename_buf_size` | `mz_uint` | Capacity in bytes of the output buffer for the archive member name. † |

**LMX result type:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_filename ( mz_zip_archive * pZip , mz_uint file_index , char * pFilename , mz_uint filename_buf_size )
```

Returns the number of bytes written to pFilename, or if filename_buf_size is 0 this function returns the number of bytes needed to fully store the filename.

**Native result:** `mz_uint`.

**Call shape [`mz_zip_reader_get_filename`](../archive.lm2#L9597):**

```lm2
archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4850)

Source: [miniz_zip.h:272](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L272) · [miniz_zip.h:273](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_get_filename](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)


<a id="method-capi_e7b8bf4625e1259b"></a>
## `mz_zip_reader_get_num_files`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_num_files ( mz_zip_archive * pZip )
```

Returns the total number of files in the archive.

**Native result:** `mz_uint`.

**Call shape [`mz_zip_reader_get_num_files`](../archive.lm2#L10268):**

```lm2
archive\miniz\mz_zip_reader_get_num_files(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4816)

Source: [miniz_zip.h:244](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L244) · [miniz_zip.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_get_num_files](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)


<a id="method-capi_e4c7bf92a2047e04"></a>
## `mz_zip_reader_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `size` | `mz_uint64` | Total size in bytes of the ZIP archive being read or validated. † |
| `flags` | `mz_uint` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init ( mz_zip_archive * pZip , mz_uint64 size , mz_uint flags )
```

These functions read and validate the archive's central directory.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init`](../archive.lm2#L9437):**

```lm2
archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1016)

Source: [miniz_zip.h:214](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L214) · [miniz_zip.h:215](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)


<a id="method-capi_7636df47a151009c"></a>
## `mz_zip_reader_init_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFile` | `@MZ_FILE` | Already open C FILE containing the archive beginning at its current position; ending the reader does not close this FILE. † |
| `archive_size` | `mz_uint64` | Archive extent in bytes; zero selects the available file extent. † |
| `flags` | `mz_uint` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint64 archive_size , mz_uint flags )
```

The FILE will NOT be closed when mz_zip_reader_end() is called.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_cfile`](../archive.lm2#L9673):**

```lm2
archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1151)

Source: [miniz_zip.h:228](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L228) · [miniz_zip.h:229](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)


<a id="method-capi_3d02419a21deb369"></a>
## `mz_zip_reader_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint32` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint32 flags )
```

actual_archive_size is the true total size of the archive, which may be smaller than the file's actual size on disk. If zero the entire file is treated as the archive.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_file`](../archive.lm2#L9187):**

```lm2
archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1092)

Source: [miniz_zip.h:222](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L222) · [miniz_zip.h:223](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)


<a id="method-capi_0fa82d35d7c05e01"></a>
## `mz_zip_reader_init_file_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |
| `file_start_ofs` | `mz_uint64` | Byte offset in the file at which the ZIP archive begins. † |
| `archive_size` | `mz_uint64` | Archive extent in bytes; zero selects the available file extent. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags , mz_uint64 file_start_ofs , mz_uint64 archive_size )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_file_v2`](../archive.lm2#L9235):**

```lm2
archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1097)

Source: [miniz_zip.h:224](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)


<a id="method-capi_292fc6aa020da570"></a>
## `mz_zip_reader_init_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pMem` | `const_void_ptr` | Input memory containing the complete ZIP archive. † |
| `size` | `size_t` | Total size in bytes of the ZIP archive being read or validated. † |
| `flags` | `mz_uint` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_mem ( mz_zip_archive * pZip , const void * pMem , size_t size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_mem`](../archive.lm2#L9356):**

```lm2
archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1044)

Source: [miniz_zip.h:217](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)


<a id="method-capi_32cb31bb1efc3d54"></a>
## `mz_zip_reader_is_file_a_directory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_a_directory ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE if the archive file entry is a directory entry.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_is_file_a_directory`](../archive.lm2#L9369):**

```lm2
archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1250)

Source: [miniz_zip.h:262](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L262) · [miniz_zip.h:263](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_is_file_a_directory](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)


<a id="method-capi_68da552852528ac2"></a>
## `mz_zip_reader_is_file_encrypted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_encrypted ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE if the file is encrypted/strong encrypted.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_is_file_encrypted`](../archive.lm2#L9376):**

```lm2
archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1200)

Source: [miniz_zip.h:265](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L265) · [miniz_zip.h:266](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_is_file_encrypted](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)


<a id="method-capi_cb8be476965a67ec"></a>
## `mz_zip_reader_is_file_supported`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_supported ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE if the compression method is supported, and the file is not encrypted, and the file is not a compressed patch file.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_is_file_supported`](../archive.lm2#L9384):**

```lm2
archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1214)

Source: [miniz_zip.h:268](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L268) · [miniz_zip.h:269](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_is_file_supported](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)


<a id="method-capi_84c7483c28731ef1"></a>
## `mz_zip_reader_locate_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pName` | `const_char_ptr` | Archive member name searched in the central directory. † |
| `pComment` | `const_char_ptr` | Optional exact member comment used as an additional lookup condition. † |
| `flags` | `mz_uint` | Lookup flags selecting case-sensitive comparison and whether to ignore path components. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_zip_reader_locate_file ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags )
```

Returns -1 if the file cannot be found.

**Native result:** `int`.

**Call shape [`mz_zip_reader_locate_file`](../archive.lm2#L8989):**

```lm2
archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1470)

Source: [miniz_zip.h:277](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L277) · [miniz_zip.h:278](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_locate_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)


<a id="method-capi_f4f78a04726e62a3"></a>
## `mz_zip_reader_locate_file_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pName` | `const_char_ptr` | Archive member name searched in the central directory. † |
| `pComment` | `const_char_ptr` | Optional exact member comment used as an additional lookup condition. † |
| `flags` | `mz_uint` | Lookup flags selecting case-sensitive comparison and whether to ignore path components. † |
| `file_index` | `@mz_uint32` | Receives the central-directory index of the matching archive member. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_locate_file_v2 ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags , mz_uint32 * file_index )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_locate_file_v2`](../archive.lm2#L9007):**

```lm2
archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1479)

Source: [miniz_zip.h:279](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_locate_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)


<a id="method-capi_77f6932b6bb735b5"></a>
## `mz_zip_set_last_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `err_num` | `mz_zip_error` | Error enumeration stored as the archive last-error state. † |

**LMX result type:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_set_last_error ( mz_zip_archive * pZip , mz_zip_error err_num )
```

Note that the m_last_error functionality is not thread safe.

**Native result:** `mz_zip_error`.

**Call shape [`mz_zip_set_last_error`](../archive.lm2#L9642):**

```lm2
archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4683)

Source: [miniz_zip.h:255](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L255) · [miniz_zip.h:256](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_set_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)


<a id="method-capi_f8fbc6c1d3c1e544"></a>
## `mz_zip_validate_archive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_archive ( mz_zip_archive * pZip , mz_uint flags )
```

Validates an entire archive by calling mz_zip_validate_file() on each file.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_archive`](../archive.lm2#L9396):**

```lm2
archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2566)

Source: [miniz_zip.h:343](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L343) · [miniz_zip.h:344](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)


<a id="method-capi_40fd7c8600304036"></a>
## `mz_zip_validate_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )
```

It also validates that each file can be successfully uncompressed unless the MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY is specified.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_file`](../archive.lm2#L9506):**

```lm2
archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2351)

Source: [miniz_zip.h:340](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L340) · [miniz_zip.h:341](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)


<a id="method-capi_2b04a0b726419578"></a>
## `mz_zip_validate_file_archive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file_archive ( const char * pFilename , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_file_archive`](../archive.lm2#L8550):**

```lm2
archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2658)

Source: [miniz_zip.h:349](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_file_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)


<a id="method-capi_6149d9992cf253b7"></a>
## `mz_zip_validate_mem_archive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMem` | `const_void_ptr` | Input memory containing the complete ZIP archive. † |
| `size` | `size_t` | Total size in bytes of the ZIP archive being read or validated. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_mem_archive ( const void * pMem , size_t size , mz_uint flags , mz_zip_error * pErr )
```

Misc utils/helpers, valid for ZIP reading or writing

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_mem_archive`](../archive.lm2#L8627):**

```lm2
archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2616)

Source: [miniz_zip.h:346](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L346) · [miniz_zip.h:347](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_mem_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)


<a id="method-capi_4b395dcb01a81447"></a>
## `mz_zip_writer_add_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pSrc_file` | `@MZ_FILE` | Open C FILE stream supplying the member input bytes from its current position. † |
| `max_size` | `mz_uint64` | Upper bound in bytes on member data read from the source. † |
| `pFile_time` | `@const_MZ_TIME_T` | Optional modification time recorded for the new member. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `user_extra_data_local` | `const_char_ptr` | Caller extra-field bytes inserted in the local member header. † |
| `user_extra_data_local_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_local`. † |
| `user_extra_data_central` | `const_char_ptr` | Caller extra-field bytes inserted in the central-directory member header. † |
| `user_extra_data_central_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_central`. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_cfile ( mz_zip_archive * pZip , const char * pArchive_name , MZ_FILE * pSrc_file , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

Like mz_zip_writer_add_file(), except the file data is read from the specified FILE stream.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_cfile`](../archive.lm2#L9284):**

```lm2
archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3925)

Source: [miniz_zip.h:408](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L408) · [miniz_zip.h:409](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)


<a id="method-capi_9c7988bc4af24edd"></a>
## `mz_zip_writer_add_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pSrc_filename` | `const_char_ptr` | Filesystem path of the source file whose contents are added as an archive member. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION. |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_file ( mz_zip_archive * pZip , const char * pArchive_name , const char * pSrc_filename , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_file`](../archive.lm2#L8957):**

```lm2
archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3932)

Source: [miniz_zip.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L405) · [miniz_zip.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406) · [miniz_zip.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406)


<a id="method-capi_f8f87816cfd0bfa6"></a>
## `mz_zip_writer_add_from_zip_reader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pSource_zip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `src_file_index` | `mz_uint` | Index of the source archive member copied with its compressed data and metadata. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_from_zip_reader ( mz_zip_archive * pZip , mz_zip_archive * pSource_zip , mz_uint src_file_index )
```

This function fully clones the source file's compressed data (no recompression), along with its full filename, extra data (it may add or modify the zip64 local header extra data field), and the optional descriptor following the compressed data.

TODO: This func is now pretty freakin complex due to zip64, split it up?

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_from_zip_reader`](../archive.lm2#L9690):**

```lm2
archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4044)

Source: [miniz_zip.c:4043](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4043) · [miniz_zip.h:415](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L415) · [miniz_zip.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_from_zip_reader](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L416)


<a id="method-capi_ad54bcfb5a8e1925"></a>
## `mz_zip_writer_add_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const_void_ptr` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `level_and_flags` | `mz_uint` | compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION. |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , mz_uint level_and_flags )
```

level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

TODO: pArchive_name is a terrible name here!

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_mem`](../archive.lm2#L9091):**

```lm2
archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3081)

Source: [miniz_zip.c:3080](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L3080) · [miniz_zip.h:385](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L385) · [miniz_zip.h:386](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L386) · [miniz_zip.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L385)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L386)


<a id="method-capi_ef1b429c0f61b7f1"></a>
## `mz_zip_writer_add_mem_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const_void_ptr` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `uncomp_size` | `mz_uint64` | Original uncompressed byte length, used when the input is marked as already compressed. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 of the original uncompressed bytes, used for already-compressed input. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 )
```

uncomp_size/uncomp_crc32 are only used if the MZ_ZIP_FLAG_COMPRESSED_DATA flag is specified.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_mem_ex`](../archive.lm2#L9034):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3260)

Source: [miniz_zip.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L389) · [miniz_zip.h:390](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_mem_ex](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)


<a id="method-capi_c56c3269c554a3e3"></a>
## `mz_zip_writer_add_mem_ex_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const_void_ptr` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `uncomp_size` | `mz_uint64` | Original uncompressed byte length, used when the input is marked as already compressed. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 of the original uncompressed bytes, used for already-compressed input. † |
| `last_modified` | `@MZ_TIME_T` | Optional modification time for the memory-backed member. † |
| `user_extra_data_local` | `const_char_ptr` | Caller extra-field bytes inserted in the local member header. † |
| `user_extra_data_local_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_local`. † |
| `user_extra_data_central` | `const_char_ptr` | Caller extra-field bytes inserted in the central-directory member header. † |
| `user_extra_data_central_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_central`. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex_v2 ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 , MZ_TIME_T * last_modified , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_mem_ex_v2`](../archive.lm2#L9070):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3266)

Source: [miniz_zip.h:393](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_mem_ex_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)


<a id="method-capi_dc9aa06dd54011f6"></a>
## `mz_zip_writer_add_read_buf_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const_char_ptr` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `read_callback` | `mz_file_read_func` | Source callback that reads member bytes at a requested byte offset into the supplied buffer. † |
| `callback_opaque` | `@` | Caller context forwarded to the member read callback. † |
| `max_size` | `mz_uint64` | Upper bound in bytes on member data read from the source. † |
| `pFile_time` | `@const_MZ_TIME_T` | Optional modification time recorded for the new member. † |
| `pComment` | `const_void_ptr` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `user_extra_data_local` | `const_char_ptr` | Caller extra-field bytes inserted in the local member header. † |
| `user_extra_data_local_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_local`. † |
| `user_extra_data_central` | `const_char_ptr` | Caller extra-field bytes inserted in the central-directory member header. † |
| `user_extra_data_central_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_central`. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_read_buf_callback ( mz_zip_archive * pZip , const char * pArchive_name , mz_file_read_func read_callback , void * callback_opaque , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

File data is supplied via a read callback function. User mz_zip_writer_add_(c)file to add a file directly.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_read_buf_callback`](../archive.lm2#L9126):**

```lm2
archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3552)

Source: [miniz_zip.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L398) · [miniz_zip.h:399](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_read_buf_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)


<a id="method-capi_20b479f72a9b9e72"></a>
## `mz_zip_writer_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_end ( mz_zip_archive * pZip )
```

Note for the archive to be valid, it *must* have been finalized before ending (this function will not do it for you).

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_end`](../archive.lm2#L10252):**

```lm2
archive\miniz\mz_zip_writer_end(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4519)

Source: [miniz_zip.h:428](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L428) · [miniz_zip.h:429](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)


<a id="method-capi_70e24b1555acbb44"></a>
## `mz_zip_writer_finalize_archive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_archive ( mz_zip_archive * pZip )
```

An archive must be manually finalized by calling this function for it to be valid.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_finalize_archive`](../archive.lm2#L10258):**

```lm2
archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4406)

Source: [miniz_zip.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L420) · [miniz_zip.h:421](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_finalize_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)


<a id="method-capi_9aa063607a9573ca"></a>
## `mz_zip_writer_finalize_heap_archive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `ppBuf` | `@@` | Receives the allocated memory block containing the finalized ZIP archive. † |
| `pSize` | `@size_t` | Receives the finalized archive size in bytes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_heap_archive ( mz_zip_archive * pZip , void * * ppBuf , size_t * pSize )
```

The heap block will be allocated using the mz_zip_archive's alloc/realloc callbacks.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_finalize_heap_archive`](../archive.lm2#L9705):**

```lm2
archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4494)

Source: [miniz_zip.h:424](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L424) · [miniz_zip.h:425](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_finalize_heap_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)


<a id="method-capi_5d3c30f1d34ec896"></a>
## `mz_zip_writer_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `existing_size` | `mz_uint64` | Initial byte extent already present before new ZIP records are written. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init ( mz_zip_archive * pZip , mz_uint64 existing_size )
```

The output is streamable, i.e. file_ofs in mz_file_write_func always increases only by n

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init`](../archive.lm2#L9409):**

```lm2
archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2859)

Source: [miniz_zip.h:361](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L361) · [miniz_zip.h:362](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)


<a id="method-capi_d3f3879afaa98d9e"></a>
## `mz_zip_writer_init_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFile` | `@MZ_FILE` | Already open C FILE used as the archive output stream. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_cfile`](../archive.lm2#L9656):**

```lm2
archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2966)

Source: [miniz_zip.h:371](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)


<a id="method-capi_67c431d4531c4df0"></a>
## `mz_zip_writer_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Number of leading bytes reserved before ZIP member records. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_file`](../archive.lm2#L9201):**

```lm2
archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2914)

Source: [miniz_zip.h:369](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)


<a id="method-capi_99d878f08204a54f"></a>
## `mz_zip_writer_init_file_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Number of leading bytes reserved before ZIP member records. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_file_v2`](../archive.lm2#L9217):**

```lm2
archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2919)

Source: [miniz_zip.h:370](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)


<a id="method-capi_d5809562365996a8"></a>
## `mz_zip_writer_init_from_reader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader ( mz_zip_archive * pZip , const char * pFilename )
```

the archive is finalized the file's central directory will be hosed.

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_from_reader`](../archive.lm2#L8934):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:3075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3075)

Source: [miniz_zip.h:379](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L379) · [miniz_zip.h:380](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_from_reader](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)


<a id="method-capi_f3820213b9243617"></a>
## `mz_zip_writer_init_from_reader_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_from_reader_v2`](../archive.lm2#L9158):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2987)

Source: [miniz_zip.h:381](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_from_reader_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)


<a id="method-capi_ea7a21b05a1a8db5"></a>
## `mz_zip_writer_init_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `size_to_reserve_at_beginning` | `size_t` | Number of leading bytes reserved before ZIP member records. † |
| `initial_allocation_size` | `size_t` | Initial capacity in bytes of the growable heap archive buffer. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_heap ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_heap`](../archive.lm2#L9719):**

```lm2
archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2892)

Source: [miniz_zip.h:365](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)


<a id="method-capi_d44c78959e5cd605"></a>
## `mz_zip_writer_init_heap_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `size_to_reserve_at_beginning` | `size_t` | Number of leading bytes reserved before ZIP member records. † |
| `initial_allocation_size` | `size_t` | Initial capacity in bytes of the growable heap archive buffer. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_heap_v2 ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_heap_v2`](../archive.lm2#L9735):**

```lm2
archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2864)

Source: [miniz_zip.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_heap_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)


<a id="method-capi_db91236935cc660b"></a>
## `mz_zip_writer_init_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `existing_size` | `mz_uint64` | Initial byte extent already present before new ZIP records are written. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_v2 ( mz_zip_archive * pZip , mz_uint64 existing_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_v2`](../archive.lm2#L9423):**

```lm2
archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:2810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2810)

Source: [miniz_zip.h:363](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)


<a id="method-capi_0719b95f14a76238"></a>
## `mz_zip_zero_struct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

```c
MINIZ_EXPORT void mz_zip_zero_struct ( mz_zip_archive * pZip )
```

Important: This must be done before passing the struct to any mz_zip functions.

**Native result:** `void`.

**Call shape [`mz_zip_zero_struct`](../archive.lm2#L10348):**

```lm2
archive\miniz\mz_zip_zero_struct(input_pZip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_zip.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-959)

Source: [miniz_zip.h:238](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L238) · [miniz_zip.h:239](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_zero_struct](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)


<a id="method-capi_0b5571d1266fa001"></a>
## `tdefl_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |
| `pIn_buf` | `const_void_ptr` | Uncompressed input bytes consumed by the DEFLATE compressor. † |
| `pIn_buf_size` | `@size_t` | Length or extent of the data referenced by `pIn_buf`. † |
| `pOut_buf` | `@` | Destination buffer for compressed bytes when callback output is not configured. † |
| `pOut_buf_size` | `@size_t` | Length or extent of the data referenced by `pOut_buf`. † |
| `flush` | `tdefl_flush` | TDEFL mode selecting continued input, synchronization, history reset or stream completion. † |

**LMX result type:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress ( tdefl_compressor * d , const void * pIn_buf , size_t * pIn_buf_size , void * pOut_buf , size_t * pOut_buf_size , tdefl_flush flush )
```

Compresses a block of data, consuming as much of the specified input buffer as possible, and writing as much compressed data to the specified output buffer as possible.

**Native result:** `tdefl_status`.

**Call shape [`tdefl_compress`](../archive.lm2#L9771):**

```lm2
archive\miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1266)

Source: [miniz_tdef.h:171](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L171) · [miniz_tdef.h:172](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L172)


<a id="method-capi_d0fc3ca227724ffa"></a>
## `tdefl_compress_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |
| `pIn_buf` | `const_void_ptr` | Uncompressed input bytes consumed by the DEFLATE compressor. † |
| `in_buf_size` | `size_t` | Number of uncompressed input bytes, all consumed by this callback-output helper. † |
| `flush` | `tdefl_flush` | TDEFL mode selecting continued input, synchronization, history reset or stream completion. † |

**LMX result type:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress_buffer ( tdefl_compressor * d , const void * pIn_buf , size_t in_buf_size , tdefl_flush flush )
```

tdefl_compress_buffer() always consumes the entire input buffer.

**Native result:** `tdefl_status`.

**Call shape [`tdefl_compress_buffer`](../archive.lm2#L9788):**

```lm2
archive\miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1334)

Source: [miniz_tdef.h:175](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L175) · [miniz_tdef.h:176](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compress_buffer](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L176)


<a id="method-capi_62a1477e58e0e8d6"></a>
## `tdefl_compress_mem_to_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrc_buf` | `const_void_ptr` | Pointer and size of source block to compress. (argument 1 of the source group `pSrc_buf, src_buf_len`). |
| `src_buf_len` | `size_t` | Pointer and size of source block to compress. (argument 2 of the source group `pSrc_buf, src_buf_len`). |
| `pOut_len` | `@size_t` | Receives the size in bytes of the allocated compressed output. † |
| `flags` | `int` | The max match finder probes (default is 128) logically OR'd against the above flags. Higher probes are slower but improve compression. |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tdefl_compress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

The caller must free() the returned block when it's no longer needed.

**Native result:** `void *`.

**Call shape [`tdefl_compress_mem_to_heap`](../archive.lm2#L8647):**

```lm2
archive\miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1433)

Source: [miniz_tdef.h:55](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L55) · [miniz_tdef.h:56](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L56) · [miniz_tdef.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L51) · [miniz_tdef.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L50)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compress_mem_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L56)


<a id="method-capi_ac070b74ea31a6c0"></a>
## `tdefl_compress_mem_to_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut_buf` | `@` | Destination buffer receiving the compressed DEFLATE or zlib stream. † |
| `out_buf_len` | `size_t` | Capacity in bytes of the compressed-output destination. † |
| `pSrc_buf` | `const_void_ptr` | Uncompressed source bytes to encode. † |
| `src_buf_len` | `size_t` | Number of uncompressed source bytes. † |
| `flags` | `int` | TDEFL options combining dictionary-search effort with zlib framing, checksum and parsing/Huffman choices. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t tdefl_compress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

Returns 0 on failure.

**Native result:** `size_t`.

**Call shape [`tdefl_compress_mem_to_mem`](../archive.lm2#L8897):**

```lm2
archive\miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1448)

Source: [miniz_tdef.h:59](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L59) · [miniz_tdef.h:60](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compress_mem_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L60)


<a id="method-capi_f3be2dd189ecc18e"></a>
## `tdefl_compress_mem_to_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pBuf` | `const_void_ptr` | Uncompressed source bytes to encode. † |
| `buf_len` | `size_t` | Number of uncompressed source bytes. † |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Sink callback receiving compressed chunks and returning whether the bytes were accepted. † |
| `pPut_buf_user` | `@` | Caller context forwarded unchanged to the compressed-output callback. † |
| `flags` | `int` | TDEFL options combining dictionary-search effort with zlib framing, checksum and parsing/Huffman choices. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool tdefl_compress_mem_to_output ( const void * pBuf , size_t buf_len , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

tdefl_compress_mem_to_output() compresses a block to an output stream. The above helpers use this function internally.

**Native result:** `mz_bool`.

**Call shape [`tdefl_compress_mem_to_output`](../archive.lm2#L8678):**

```lm2
archive\miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1386)

Source: [miniz_tdef.h:78](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L78) · [miniz_tdef.h:79](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L79)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compress_mem_to_output](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L79)


<a id="method-capi_3322e95e25579dd6"></a>
## `tdefl_compressor_alloc`

### Arguments

No arguments.

**LMX result type:** `@tdefl_compressor`.

```c
MINIZ_EXPORT tdefl_compressor * tdefl_compressor_alloc ( void )
```

structure size and allocation mechanism.

**Native result:** `tdefl_compressor *`.

**Call shape [`tdefl_compressor_alloc`](../archive.lm2#L10190):**

```lm2
archive\miniz\tdefl_compressor_alloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [miniz_tdef.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1583)

Source: [miniz_tdef.h:190](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L190) · [miniz_tdef.h:191](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L191)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compressor_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L191)


<a id="method-capi_ee4ddda6c61f487b"></a>
## `tdefl_compressor_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pComp` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |

```c
MINIZ_EXPORT void tdefl_compressor_free ( tdefl_compressor * pComp )
```

**Native result:** `void`.

**Call shape [`tdefl_compressor_free`](../archive.lm2#L10385):**

```lm2
archive\miniz\tdefl_compressor_free(input_pComp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1588)

Source: [miniz_tdef.h:192](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L192)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_compressor_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L192)


<a id="method-capi_fe101b284fd175d5"></a>
## `tdefl_create_comp_flags_from_zip_params`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |
| `window_bits` | `int` | 15 selects a zlib header and Adler-32 footer; -15 selects a raw DEFLATE stream. † |
| `strategy` | `int` | Compression strategy such as default, filtered, Huffman-only, run-length or fixed Huffman codes. † |

**LMX result type:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint tdefl_create_comp_flags_from_zip_params ( int level , int window_bits , int strategy )
```

strategy may be either MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, or MZ_FIXED

level may actually range from [0,10] (10 is a "hidden" max level, where we want a bit more compression and it's fine if throughput to fall off a cliff on some files).

**Native result:** `mz_uint`.

**Call shape [`tdefl_create_comp_flags_from_zip_params`](../archive.lm2#L8450):**

```lm2
archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1462)

Source: [miniz_tdef.c:1461](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1461) · [miniz_tdef.h:184](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L184) · [miniz_tdef.h:185](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L185)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_create_comp_flags_from_zip_params](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L185)


<a id="method-capi_f35053ed03415d0f"></a>
## `tdefl_get_adler32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |

**LMX result type:** `mz_uint32`.

```c
MINIZ_EXPORT mz_uint32 tdefl_get_adler32 ( tdefl_compressor * d )
```

**Native result:** `mz_uint32`.

**Call shape [`tdefl_get_adler32`](../archive.lm2#L10368):**

```lm2
archive\miniz\tdefl_get_adler32(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1381)

Source: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_get_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)


<a id="method-capi_cb94c40d311a2973"></a>
## `tdefl_get_prev_return_status`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |

**LMX result type:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_get_prev_return_status ( tdefl_compressor * d )
```

**Native result:** `tdefl_status`.

**Call shape [`tdefl_get_prev_return_status`](../archive.lm2#L10377):**

```lm2
archive\miniz\tdefl_get_prev_return_status(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1376)

Source: [miniz_tdef.h:178](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L178)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_get_prev_return_status](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L178)


<a id="method-capi_50d50212ecf3a801"></a>
## `tdefl_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Sink callback receiving compressed chunks and returning whether the bytes were accepted. † |
| `pPut_buf_user` | `@` | Caller context forwarded unchanged to the compressed-output callback. † |
| `flags` | `int` | See the above enums (TDEFL_HUFFMAN_ONLY, TDEFL_WRITE_ZLIB_HEADER, etc.) |

**LMX result type:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_init ( tdefl_compressor * d , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Native result:** `tdefl_status`.

**Call shape [`tdefl_init`](../archive.lm2#L9804):**

```lm2
archive\miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1340)

Source: [miniz_tdef.h:168](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L168) · [miniz_tdef.h:169](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L169)


<a id="method-capi_8874763e3c9bfeae"></a>
## `tdefl_write_image_to_png_file_in_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pImage` | `const_void_ptr` | Input pixels as tightly packed 8-bit channels, with w × num_chans bytes per row. † |
| `w` | `int` | Image width in pixels. † |
| `h` | `int` | Image height in pixels. † |
| `num_chans` | `int` | Channels per pixel: 1 grayscale, 2 grayscale plus alpha, 3 RGB or 4 RGBA. † |
| `pLen_out` | `@size_t` | Receives the encoded PNG file length in bytes. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out )
```

**Native result:** `void *`.

**Call shape [`tdefl_write_image_to_png_file_in_memory`](../archive.lm2#L8568):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1573)

Source: [miniz_tdef.h:73](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_write_image_to_png_file_in_memory](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)


<a id="method-capi_cb266e447308f882"></a>
## `tdefl_write_image_to_png_file_in_memory_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pImage` | `const_void_ptr` | Input pixels as tightly packed 8-bit channels, with w × num_chans bytes per row. † |
| `w` | `int` | Image width in pixels. † |
| `h` | `int` | Image height in pixels. † |
| `num_chans` | `int` | Channels per pixel: 1 grayscale, 2 grayscale plus alpha, 3 RGB or 4 RGBA. † |
| `pLen_out` | `@size_t` | Receives the encoded PNG file length in bytes. † |
| `level` | `mz_uint` | DEFLATE compression level used for the PNG image data. † |
| `flip` | `mz_bool` | If true, reads image rows in reverse order to flip the PNG vertically. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory_ex ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out , mz_uint level , mz_bool flip )
```

The caller must mz_free() the returned heap block (which will typically be larger than *pLen_out) when it's no longer needed.

Simple PNG writer function by Alex Evans, 2011. Released into the public domain: https://gist.github.com/908299, more context at
http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.
This is actually a modification of Alex's original code so PNG files generated by this function pass pngcheck.

**Native result:** `void *`.

**Call shape [`tdefl_write_image_to_png_file_in_memory_ex`](../archive.lm2#L8592):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tdef.c:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1490)

Source: [miniz_tdef.c:1487](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1487) · [miniz_tdef.h:71](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L71) · [miniz_tdef.h:72](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L72)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_write_image_to_png_file_in_memory_ex](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L72)


<a id="method-capi_226335b40e2a1184"></a>
## `tinfl_decompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@tinfl_decompressor` | Inflater state with bit-buffer position, Huffman decoding tables, dictionary-distance state and checksum. † |
| `pIn_buf_next` | `@const_mz_uint8` | Next compressed input bytes of the DEFLATE or zlib stream. † |
| `pIn_buf_size` | `@size_t` | Available input byte count on entry; receives the number of bytes consumed. † |
| `pOut_buf_start` | `@mz_uint8` | Start of the output/dictionary storage used to resolve backward DEFLATE references. † |
| `pOut_buf_next` | `@mz_uint8` | Next output position within the output/dictionary buffer. † |
| `pOut_buf_size` | `@size_t` | Writable output byte count on entry; receives the number of bytes produced. † |
| `decomp_flags` | `const_mz_uint32` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `tinfl_status`.

```c
MINIZ_EXPORT tinfl_status tinfl_decompress ( tinfl_decompressor * r , const mz_uint8 * pIn_buf_next , size_t * pIn_buf_size , mz_uint8 * pOut_buf_start , mz_uint8 * pOut_buf_next , size_t * pOut_buf_size , const mz_uint32 decomp_flags )
```

This is a universal API, i.e. it can be used as a building block to build any desired higher level decompression API. In the limit case, it can be called once per every byte input or output.

**Native result:** `tinfl_status`.

**Call shape [`tinfl_decompress`](../archive.lm2#L9828):**

```lm2
archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tinfl.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-187)

Source: [miniz_tinfl.h:103](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L103) · [miniz_tinfl.h:104](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L104)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_b0f0f190f13e9c21"></a>
## `tinfl_decompress_mem_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIn_buf` | `const_void_ptr` | Next compressed input bytes of the DEFLATE or zlib stream. † |
| `pIn_buf_size` | `@size_t` | Length or extent of the data referenced by `pIn_buf`. † |
| `pPut_buf_func` | `tinfl_put_buf_func_ptr` | Sink callback receiving decompressed chunks from the internal output buffer. † |
| `pPut_buf_user` | `@` | Caller context passed unchanged to the decompressed-output callback. † |
| `flags` | `int` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int tinfl_decompress_mem_to_callback ( const void * pIn_buf , size_t * pIn_buf_size , tinfl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Native result:** `int`.

**Call shape [`tinfl_decompress_mem_to_callback`](../archive.lm2#L8610):**

```lm2
archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tinfl.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-729)

Source: [miniz_tinfl.h:42](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L42)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_09ce39c7fe43d743"></a>
## `tinfl_decompress_mem_to_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrc_buf` | `const_void_ptr` | Pointer and size of the Deflate or zlib source data to decompress. (argument 1 of the source group `pSrc_buf, src_buf_len`). |
| `src_buf_len` | `size_t` | Pointer and size of the Deflate or zlib source data to decompress. (argument 2 of the source group `pSrc_buf, src_buf_len`). |
| `pOut_len` | `@size_t` | Receives the decompressed output length in bytes. † |
| `flags` | `int` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tinfl_decompress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

The caller must call mz_free() on the returned block when it's no longer needed.

Higher level helper functions.

**Native result:** `void *`.

**Call shape [`tinfl_decompress_mem_to_heap`](../archive.lm2#L8658):**

```lm2
archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tinfl.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-682)

Source: [miniz_tinfl.c:681](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.c#L681) · [miniz_tinfl.h:31](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L31) · [miniz_tinfl.h:32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L32) · [miniz_tinfl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L27)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_5dc36e2519671f9d"></a>
## `tinfl_decompress_mem_to_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut_buf` | `@` | Destination buffer for decompressed bytes. † |
| `out_buf_len` | `size_t` | Capacity in bytes of the decompressed-output buffer. † |
| `pSrc_buf` | `const_void_ptr` | Input bytes containing the compressed DEFLATE or zlib stream. † |
| `src_buf_len` | `size_t` | Size in bytes of the compressed input. † |
| `flags` | `int` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t tinfl_decompress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

Returns TINFL_DECOMPRESS_MEM_TO_MEM_FAILED on failure, or the number of bytes written on success.

**Native result:** `size_t`.

**Call shape [`tinfl_decompress_mem_to_mem`](../archive.lm2#L8907):**

```lm2
archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tinfl.c:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-720)

Source: [miniz_tinfl.h:35](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L35) · [miniz_tinfl.h:37](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_1e8a58f36d12c21b"></a>
## `tinfl_decompressor_alloc`

### Arguments

No arguments.

**LMX result type:** `@tinfl_decompressor`.

```c
MINIZ_EXPORT tinfl_decompressor * tinfl_decompressor_alloc ( void )
```

structure size and allocation mechanism.

**Native result:** `tinfl_decompressor *`.

**Call shape [`tinfl_decompressor_alloc`](../archive.lm2#L10199):**

```lm2
archive\miniz\tinfl_decompressor_alloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [miniz_tinfl.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-760)

Source: [miniz_tinfl.h:50](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L50) · [miniz_tinfl.h:51](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L51)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_c8dfb5b4d6412cfc"></a>
## `tinfl_decompressor_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDecomp` | `@tinfl_decompressor` | Inflater state with bit-buffer position, Huffman decoding tables, dictionary-distance state and checksum. † |

```c
MINIZ_EXPORT void tinfl_decompressor_free ( tinfl_decompressor * pDecomp )
```

**Native result:** `void`.

**Call shape [`tinfl_decompressor_free`](../archive.lm2#L10394):**

```lm2
archive\miniz\tinfl_decompressor_free(input_pDecomp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [miniz_tinfl.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-768)

Source: [miniz_tinfl.h:52](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L52)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_604230d50754f693"></a>
## `uncompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Compressed source size in bytes. † |

**LMX result type:** `int`.

```c
static int uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape [`uncompress`](../archive.lm2#L9870):**

```lm2
archive\miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567)

Source: [miniz.h:567](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L567)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: uncompress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L567)


<a id="method-capi_33dafdf976016d37"></a>
## `uncompress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const_uchar_ptr` | Source data used by the operation. † |
| `pSource_len` | `@mz_ulong` | Length or extent of the data referenced by `pSource`. † |

**LMX result type:** `int`.

```c
static int uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Native result:** `int`.

**Call shape [`uncompress2`](../archive.lm2#L9921):**

```lm2
archive\miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572)

Source: [miniz.h:572](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L572)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: uncompress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L572)


<a id="method-capi_60cab15d4f2f811e"></a>
## `zError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Miniz/zlib-style status code to translate into an error string. † |

**LMX result type:** `const_char_ptr`.

```c
static const char * zError ( int err )
```

**Native result:** `const char *`.

**Call shape [`zError`](../archive.lm2#L8436):**

```lm2
archive\miniz\zError(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591)

Source: [miniz.h:591](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: zError](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)
