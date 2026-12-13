# systems:miniz — method reference

Pinned source version: `3.1.2`. License: MIT.

<a id="example"></a>
## LMX example · `mz_crc32`

Compute CRC-32 before archiving the nine ASCII bytes `123456789`. Start a new sequence with zero.

```lm2
ZipChecksum:
    const: @uchar: bytes
    return: archive\miniz\mz_ulong
    run:
        archive\miniz\mz_ulong: initial := 0
        size_t: count := 9
        return: archive\miniz\mz_crc32(initial bytes count)
```

The checksum is 3421780262. Including a trailing terminator would change the input length.

[`mz_crc32`](#method-capi_21c948acc80dbbdd)

## Practical examples

- [Write and read a named ZIP entry in memory](#scenario-miniz-memory-zip)
- [Compress a raw DEFLATE stream](#scenario-miniz-raw-deflate)

## Function examples

[`mz_deflateEnd`](#worked-capi_fd55cfad963f3f8e) · [`mz_inflateEnd`](#worked-capi_9709811cc931661c) · [`mz_zip_get_central_dir_size`](#worked-capi_677316e56f9910b4) · [`tdefl_get_adler32`](#worked-capi_f35053ed03415d0f)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_c59c05919ff2347f"></a>
## `adler32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `adler` | `mz_ulong` | Previous Adler-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const: @uchar` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
static mz_ulong adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape [`adler32`](../archive.lm2#L9002):**

```lm2
archive\miniz\adler32(input_adler input_ptr input_buf_len)
```

**Implementation in header:** [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583) · [LMX adapter: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8992)

Source: [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583) · [LMX adapter: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8992)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:583 (miniz: adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583) · [LMX adapter: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8992)


<a id="method-capi_bc952607fe3b0677"></a>
## `compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `int`.

```c
static int compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape [`compress`](../archive.lm2#L10058):**

```lm2
archive\miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Implementation in header:** [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

Source: [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:526 (miniz: compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)


<a id="method-capi_a4ba37a309eadc2d"></a>
## `compress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |

**LMX result type:** `int`.

```c
static int compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Native result:** `int`.

**Call shape [`compress2`](../archive.lm2#L10103):**

```lm2
archive\miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

**Implementation in header:** [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530) · [LMX adapter: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

Source: [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530) · [LMX adapter: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:530 (miniz: compress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530) · [LMX adapter: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)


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

**Call shape [`compressBound`](../archive.lm2#L10330):**

```lm2
archive\miniz\compressBound(input_source_len)
```

**Implementation in header:** [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534) · [LMX adapter: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

Source: [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534) · [LMX adapter: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:534 (miniz: compressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534) · [LMX adapter: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)


<a id="method-capi_d0506acf5bd86049"></a>
## `crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `mz_ulong` | Previous CRC-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const: @uchar` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
static mz_ulong crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape [`crc32`](../archive.lm2#L9025):**

```lm2
archive\miniz\crc32(input_crc input_ptr input_buf_len)
```

**Implementation in header:** [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578) · [LMX adapter: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9015)

Source: [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578) · [LMX adapter: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9015)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:578 (miniz: crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578) · [LMX adapter: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9015)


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

**Call shape [`deflate`](../archive.lm2#L8856):**

```lm2
archive\miniz\deflate(input_pStream input_flush)
```

**Implementation in header:** [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

Source: [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-381) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:514 (miniz: deflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)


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

**Call shape [`deflateBound`](../archive.lm2#L8979):**

```lm2
archive\miniz\deflateBound(input_pStream input_source_len)
```

**Implementation in header:** [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

Source: [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:522 (miniz: deflateBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)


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

**Call shape [`deflateEnd`](../archive.lm2#L10195):**

```lm2
archive\miniz\deflateEnd(input_pStream)
```

**Implementation in header:** [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

Source: [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:518 (miniz: deflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_3ee4f2b0d810cc13"></a>
## `deflateInit`

Compatiblity with zlib API. See called functions for documentation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `level` | `int` | must be between [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. level 1 enables a specially optimized compression function that's been optimized purely for performance, not ratio. (This special func. is currently only enabled when MINIZ_USE_UNALIGNED_LOADS_AND_STORES and MINIZ_LITTLE_ENDIAN are defined.) |

**LMX result type:** `int`.

```c
static int deflateInit ( mz_streamp pStream , int level )
```

**Native result:** `int`.

**Call shape [`deflateInit`](../archive.lm2#L8906):**

```lm2
archive\miniz\deflateInit(input_pStream input_level)
```

**Implementation in header:** [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

Source: [miniz.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-501) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-359) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:502 (miniz: deflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)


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

**Call shape [`deflateInit2`](../archive.lm2#L8953):**

```lm2
archive\miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

**Implementation in header:** [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506) · [LMX adapter: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

Source: [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506) · [LMX adapter: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:506 (miniz: deflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506) · [LMX adapter: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)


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

**Call shape [`deflateReset`](../archive.lm2#L10200):**

```lm2
archive\miniz\deflateReset(input_pStream)
```

**Implementation in header:** [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

Source: [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:510 (miniz: deflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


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

**Call shape [`inflate`](../archive.lm2#L8868):**

```lm2
archive\miniz\inflate(input_pStream input_flush)
```

**Implementation in header:** [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

Source: [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-424) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:557 (miniz: inflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)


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

**Call shape [`inflateEnd`](../archive.lm2#L10205):**

```lm2
archive\miniz\inflateEnd(input_pStream)
```

**Implementation in header:** [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

Source: [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:562 (miniz: inflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_3cf9c1a34b51209b"></a>
## `inflateInit`

Compatiblity with zlib API. See called functions for documentation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
static int inflateInit ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`inflateInit`](../archive.lm2#L10211):**

```lm2
archive\miniz\inflateInit(input_pStream)
```

**Implementation in header:** [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

Source: [miniz.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-541) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:542 (miniz: inflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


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

**Call shape [`inflateInit2`](../archive.lm2#L8926):**

```lm2
archive\miniz\inflateInit2(input_pStream input_window_bits)
```

**Implementation in header:** [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547) · [LMX adapter: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

Source: [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547) · [LMX adapter: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:547 (miniz: inflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547) · [LMX adapter: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)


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

**Call shape [`inflateReset`](../archive.lm2#L10216):**

```lm2
archive\miniz\inflateReset(input_pStream)
```

**Implementation in header:** [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

Source: [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:552 (miniz: inflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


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

**Call shape [`miniz_def_alloc_func`](../archive.lm2#L9092):**

```lm2
archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
```

**C implementation:** [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

Source: [miniz_common.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=en#line-80) · [LMX adapter: archive.lm2:9084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9084) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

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

**Call shape [`miniz_def_free_func`](../archive.lm2#L10457):**

```lm2
archive\miniz\miniz_def_free_func(input_opaque input_address)
```

**C implementation:** [miniz.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-171)

Source: [miniz_common.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=en#line-81) · [LMX adapter: archive.lm2:10452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10452) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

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

**Call shape [`miniz_def_realloc_func`](../archive.lm2#L9048):**

```lm2
archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
```

**C implementation:** [miniz.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-176)

Source: [miniz_common.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=en#line-82) · [LMX adapter: archive.lm2:9039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9039) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_b8b4c65c54f7017d"></a>
## `mz_adler32`

mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `adler` | `mz_ulong` | Previous Adler-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const: @uchar` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape [`mz_adler32`](../archive.lm2#L9011):**

```lm2
archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
```

<details>
<summary>Details from the library documentation</summary>

------------------- zlib-style API's

</details>

**C implementation:** [miniz.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-40)

Source: [miniz.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-38) · [miniz.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-249) · [LMX adapter: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8992) · [miniz.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-250) · [LMX adapter: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8992)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:250 (miniz: mz_adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-250) · [LMX adapter: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8992)


<a id="method-capi_72023918e9f80a10"></a>
## `mz_compress`

Returns MZ_OK on success, or one of the error codes from mz_deflate() on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape [`mz_compress`](../archive.lm2#L10067):**

```lm2
archive\miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
```

**C implementation:** [miniz.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-348)

Source: [miniz.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-401) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047) · [miniz.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-402) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:402 (miniz: mz_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-402) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)


<a id="method-capi_555c2ee30d704c4f"></a>
## `mz_compress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |
| `level` | `int` | Compression-effort level: zero stores data, higher levels search more thoroughly, and the default selects level 6. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Native result:** `int`.

**Call shape [`mz_compress2`](../archive.lm2#L10113):**

```lm2
archive\miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

**C implementation:** [miniz.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-318)

Source: [miniz.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-403) · [LMX adapter: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:403 (miniz: mz_compress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-403) · [LMX adapter: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)


<a id="method-capi_f3b4f0cf04ba26ce"></a>
## `mz_compressBound`

mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_compressBound ( mz_ulong source_len )
```

**Native result:** `mz_ulong`.

**Call shape [`mz_compressBound`](../archive.lm2#L10337):**

```lm2
archive\miniz\mz_compressBound(input_source_len)
```

**C implementation:** [miniz.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-353)

Source: [miniz.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-405) · [LMX adapter: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325) · [miniz.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-406) · [LMX adapter: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:406 (miniz: mz_compressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-406) · [LMX adapter: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)


<a id="method-capi_21c948acc80dbbdd"></a>
## `mz_crc32`

mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `mz_ulong` | Previous CRC-32 checksum to extend with the supplied bytes. † |
| `ptr` | `const: @uchar` | Input bytes incorporated into the checksum; NULL requests the initial checksum value. † |
| `buf_len` | `size_t` | Number of input bytes incorporated into the checksum. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Native result:** `mz_ulong`.

**Call shape [`mz_crc32`](../archive.lm2#L9034):**

```lm2
archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
```

**C implementation — source variants:** [miniz.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-70) · [miniz.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-95)

Source: [miniz.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-253) · [LMX adapter: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9015) · [miniz.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-254) · [LMX adapter: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9015)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:254 (miniz: mz_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-254) · [LMX adapter: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9015)


<a id="method-capi_40d79121165e2875"></a>
## `mz_deflate`

MZ_BUF_ERROR if no forward progress is possible because the input and/or output buffers are empty. (Fill up the input buffer or free up some output space and try again.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | is the stream to read from and write to. You must initialize/update the next_in, avail_in, next_out, and avail_out members. flush may be MZ_NO_FLUSH, MZ_PARTIAL_FLUSH/MZ_SYNC_FLUSH, MZ_FULL_FLUSH, or MZ_FINISH. |
| `flush` | `int` | Controls continuing, flushing pending data, resetting history or finishing the compressed stream. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflate ( mz_streamp pStream , int flush )
```

**Native result:** `int`.

**Call shape [`mz_deflate`](../archive.lm2#L8878):**

```lm2
archive\miniz\mz_deflate(input_pStream input_flush)
```

**C implementation:** [miniz.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-241)

Source: [miniz.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-388) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-389) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-381) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:389 (miniz: mz_deflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-389) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)


<a id="method-capi_05b18431bedbddd3"></a>
## `mz_deflateBound`

mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `source_len` | `mz_ulong` | Uncompressed input size in bytes, used for compression or its output-size bound. † |

**LMX result type:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

**Native result:** `mz_ulong`.

**Call shape [`mz_deflateBound`](../archive.lm2#L8987):**

```lm2
archive\miniz\mz_deflateBound(input_pStream input_source_len)
```

**C implementation:** [miniz.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-311)

Source: [miniz.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-397) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972) · [miniz.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-398) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:398 (miniz: mz_deflateBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-398) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)


<a id="method-capi_fd55cfad963f3f8e"></a>
## `mz_deflateEnd`

MZ_STREAM_ERROR if the stream is bogus.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateEnd ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`mz_deflateEnd`](../archive.lm2#L10222):**

```lm2
archive\miniz\mz_deflateEnd(input_pStream)
```

<a id="worked-capi_fd55cfad963f3f8e"></a>
**LMX example · `mz_deflateEnd`**

Compare the result of `mz_deflateEnd` with a reference value `expected` of the same type.

```lm2
int: observed := archive\miniz\mz_deflateEnd(pStream), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [miniz.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-299)

Source: [miniz.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-394) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-395) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:395 (miniz: mz_deflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-395) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_8b160baf0bceddbb"></a>
## `mz_deflateInit`

MZ_MEM_ERROR on out of memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `level` | `int` | must be between [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. level 1 enables a specially optimized compression function that's been optimized purely for performance, not ratio. (This special func. is currently only enabled when MINIZ_USE_UNALIGNED_LOADS_AND_STORES and MINIZ_LITTLE_ENDIAN are defined.) |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateInit ( mz_streamp pStream , int level )
```

**Native result:** `int`.

**Call shape [`mz_deflateInit`](../archive.lm2#L8915):**

```lm2
archive\miniz\mz_deflateInit(input_pStream input_level)
```

**C implementation:** [miniz.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-191)

Source: [miniz.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-366) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-367) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-359) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:367 (miniz: mz_deflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-367) · [LMX adapter: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)


<a id="method-capi_09a1b5e3c4e812f4"></a>
## `mz_deflateInit2`

mem_level must be between [1, 9] (it's checked but ignored by miniz.c)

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

**Native result:** `int`.

**Call shape [`mz_deflateInit2`](../archive.lm2#L8967):**

```lm2
archive\miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

**C implementation:** [miniz.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-196)

Source: [miniz.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-373) · [LMX adapter: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939) · [miniz.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-374) · [LMX adapter: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:374 (miniz: mz_deflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-374) · [LMX adapter: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)


<a id="method-capi_98558f4f5728cb97"></a>
## `mz_deflateReset`

Quickly resets a compressor without having to reallocate anything. Same as calling mz_deflateEnd() followed by mz_deflateInit()/mz_deflateInit2().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_deflateReset ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`mz_deflateReset`](../archive.lm2#L10229):**

```lm2
archive\miniz\mz_deflateReset(input_pStream)
```

**C implementation:** [miniz.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-232)

Source: [miniz.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-376) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-377) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:377 (miniz: mz_deflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-377) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_4b26e7e3cf4f523a"></a>
## `mz_error`

Returns a string description of the specified error code, or NULL if the error code is invalid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Miniz/zlib-style status code to translate into an error string. † |

**LMX result type:** `const: @char`.

```c
MINIZ_EXPORT const char * mz_error ( int err )
```

**Native result:** `const char *`.

**Call shape [`mz_error`](../archive.lm2#L8590):**

```lm2
archive\miniz\mz_error(input_err)
```

**C implementation:** [miniz.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-599)

Source: [miniz.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-447) · [LMX adapter: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8584) · [miniz.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-448) · [LMX adapter: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8584)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:448 (miniz: mz_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-448) · [LMX adapter: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8584)


<a id="method-capi_0ec4fb639fcb5067"></a>
## `mz_free`

mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Heap block returned by a miniz allocation-based helper, released with the configured free operation. † |

```c
MINIZ_EXPORT void mz_free ( void * p )
```

**Native result:** `void`.

**Call shape [`mz_free`](../archive.lm2#L10468):**

```lm2
archive\miniz\mz_free(input_p)
```

**C implementation:** [miniz.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-161)

Source: [miniz.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-245) · [LMX adapter: archive.lm2:10461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10461) · [miniz.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-246) · [LMX adapter: archive.lm2:10461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10461)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:246 (miniz: mz_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-246) · [LMX adapter: archive.lm2:10461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10461)


<a id="method-capi_0a7f37cc739377f8"></a>
## `mz_inflate`

with more input data, or with more room in the output buffer (except when using single call decompression, described above).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | is the stream to read from and write to. You must initialize/update the next_in, avail_in, next_out, and avail_out members. flush may be MZ_NO_FLUSH, MZ_SYNC_FLUSH, or MZ_FINISH. On the first call, if flush is MZ_FINISH it's assumed the input and output buffers are both sized large enough to decompress the entire stream in a single call (this is slightly faster). MZ_FINISH implies that there are no more source bytes available beside what's already in the input buffer, and that the output buffer is large enough to hold the rest of the decompressed data. |
| `flush` | `int` | Decompression mode; MZ_FINISH states that all remaining input and enough output space are supplied. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflate ( mz_streamp pStream , int flush )
```

**Native result:** `int`.

**Call shape [`mz_inflate`](../archive.lm2#L8892):**

```lm2
archive\miniz\mz_inflate(input_pStream input_flush)
```

**C implementation:** [miniz.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-438)

Source: [miniz.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-435) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-436) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-424) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:436 (miniz: mz_inflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-436) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)


<a id="method-capi_9709811cc931661c"></a>
## `mz_inflateEnd`

Deinitializes a decompressor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateEnd ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`mz_inflateEnd`](../archive.lm2#L10235):**

```lm2
archive\miniz\mz_inflateEnd(input_pStream)
```

<a id="worked-capi_9709811cc931661c"></a>
**LMX example · `mz_inflateEnd`**

Compare the result of `mz_inflateEnd` with a reference value `expected` of the same type.

```lm2
int: observed := archive\miniz\mz_inflateEnd(pStream), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [miniz.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-550)

Source: [miniz.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-438) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-439) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:439 (miniz: mz_inflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-439) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_213613305d65ad73"></a>
## `mz_inflateInit`

Initializes a decompressor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`mz_inflateInit`](../archive.lm2#L10241):**

```lm2
archive\miniz\mz_inflateInit(input_pStream)
```

**C implementation:** [miniz.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-407)

Source: [miniz.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-412) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-413) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:413 (miniz: mz_inflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-413) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_fbbab96256893106"></a>
## `mz_inflateInit2`

window_bits must be MZ_DEFAULT_WINDOW_BITS (to parse zlib header/footer) or -MZ_DEFAULT_WINDOW_BITS (raw deflate).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |
| `window_bits` | `int` | 15 selects a zlib header and Adler-32 footer; -15 selects a raw DEFLATE stream. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit2 ( mz_streamp pStream , int window_bits )
```

**Native result:** `int`.

**Call shape [`mz_inflateInit2`](../archive.lm2#L8934):**

```lm2
archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
```

**C implementation:** [miniz.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-371)

Source: [miniz.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-416) · [LMX adapter: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919) · [miniz.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-417) · [LMX adapter: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:417 (miniz: mz_inflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-417) · [LMX adapter: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)


<a id="method-capi_6fd6c34ea861706f"></a>
## `mz_inflateReset`

Quickly resets a compressor without having to reallocate anything. Same as calling mz_inflateEnd() followed by mz_inflateInit()/mz_inflateInit2().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStream` | `mz_streamp` | Compression or decompression stream, including input, output and internal state. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_inflateReset ( mz_streamp pStream )
```

**Native result:** `int`.

**Call shape [`mz_inflateReset`](../archive.lm2#L10248):**

```lm2
archive\miniz\mz_inflateReset(input_pStream)
```

**C implementation:** [miniz.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-412)

Source: [miniz.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-419) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-420) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:420 (miniz: mz_inflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-420) · [LMX adapter: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)


<a id="method-capi_a6632eacde0ce3b4"></a>
## `mz_uncompress`

Returns MZ_OK on success, or one of the error codes from mz_inflate() on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Compressed source size in bytes. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape [`mz_uncompress`](../archive.lm2#L10076):**

```lm2
archive\miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

**C implementation:** [miniz.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-592)

Source: [miniz.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-442) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047) · [miniz.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-443) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:443 (miniz: mz_uncompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-443) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)


<a id="method-capi_7b92bb30ed781088"></a>
## `mz_uncompress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `pSource_len` | `@mz_ulong` | Length or extent of the data referenced by `pSource`. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Native result:** `int`.

**Call shape [`mz_uncompress2`](../archive.lm2#L10129):**

```lm2
archive\miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

**C implementation:** [miniz.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-561)

Source: [miniz.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-444) · [LMX adapter: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:444 (miniz: mz_uncompress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-444) · [LMX adapter: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)


<a id="method-capi_52afddc21123888e"></a>
## `mz_version`

Returns the version string of miniz.c.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
MINIZ_EXPORT const char * mz_version ( void )
```

**Native result:** `const char *`.

**Call shape [`mz_version`](../archive.lm2#L10429):**

```lm2
archive\miniz\mz_version()
```

**C implementation:** [miniz.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-182)

Source: [miniz.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-351) · [LMX adapter: archive.lm2:10423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10423) · [miniz.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-352) · [LMX adapter: archive.lm2:10423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10423)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:352 (miniz: mz_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-352) · [LMX adapter: archive.lm2:10423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10423)


<a id="method-capi_a41c31a5fb0745bc"></a>
## `mz_zip_add_mem_to_archive_file_in_place`

TODO: Perhaps add an option to leave the existing central dir in place in case the add dies? We could then truncate the file (so the old central dir would be at the end) if something goes wrong.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const: @char` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const: @` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION. |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_add_mem_to_archive_file_in_place`](../archive.lm2#L8654):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
```

**C implementation:** [miniz_zip.c:4525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4525)

Source: [miniz_zip.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-436) · [LMX adapter: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8634) · [miniz_zip.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-437) · [LMX adapter: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8634) · [miniz_zip.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-435) · [LMX adapter: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8634)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:437 (miniz: mz_zip_add_mem_to_archive_file_in_place)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-437) · [LMX adapter: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8634)


<a id="method-capi_aa4632b7dca09c00"></a>
## `mz_zip_add_mem_to_archive_file_in_place_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const: @char` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const: @` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place_v2 ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_add_mem_to_archive_file_in_place_v2`](../archive.lm2#L8679):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
```

**C implementation:** [miniz_zip.c:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4530)

Source: [miniz_zip.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-438) · [LMX adapter: archive.lm2:8659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:438 (miniz: mz_zip_add_mem_to_archive_file_in_place_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-438) · [LMX adapter: archive.lm2:8659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8659)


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

**Call shape [`mz_zip_clear_last_error`](../archive.lm2#L10539):**

```lm2
archive\miniz\mz_zip_clear_last_error(input_pZip)
```

**C implementation:** [miniz_zip.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4704)

Source: [miniz_zip.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-258) · [LMX adapter: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:258 (miniz: mz_zip_clear_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-258) · [LMX adapter: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10534)


<a id="method-capi_21edc3a5dfdb25e9"></a>
## `mz_zip_end`

Universal end function - calls either mz_zip_reader_end() or mz_zip_writer_end().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_end ( mz_zip_archive * pZip )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_end`](../archive.lm2#L10479):**

```lm2
archive\miniz\mz_zip_end(input_pZip)
```

**C implementation:** [miniz_zip.c:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4876)

Source: [miniz_zip.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-352) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473) · [miniz_zip.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-353) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:353 (miniz: mz_zip_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-353) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)


<a id="method-capi_606d07360d716d0f"></a>
## `mz_zip_extract_archive_file_to_heap`

Returns NULL on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const: @char` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap ( const char * pZip_filename , const char * pArchive_name , size_t * pSize , mz_uint flags )
```

**Native result:** `void *`.

**Call shape [`mz_zip_extract_archive_file_to_heap`](../archive.lm2#L8697):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
```

**C implementation:** [miniz_zip.c:4662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4662)

Source: [miniz_zip.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-443) · [LMX adapter: archive.lm2:8684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8684) · [miniz_zip.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-444) · [LMX adapter: archive.lm2:8684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8684)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:444 (miniz: mz_zip_extract_archive_file_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-444) · [LMX adapter: archive.lm2:8684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8684)


<a id="method-capi_8e41cdb6c3e1f423"></a>
## `mz_zip_extract_archive_file_to_heap_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip_filename` | `const: @char` | Filesystem path of the ZIP archive opened by the helper. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pComment` | `const: @char` | Optional exact member comment used as an additional lookup condition. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap_v2 ( const char * pZip_filename , const char * pArchive_name , const char * pComment , size_t * pSize , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `void *`.

**Call shape [`mz_zip_extract_archive_file_to_heap_v2`](../archive.lm2#L8629):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
```

**C implementation:** [miniz_zip.c:4623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4623)

Source: [miniz_zip.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-445) · [LMX adapter: archive.lm2:8614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:445 (miniz: mz_zip_extract_archive_file_to_heap_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-445) · [LMX adapter: archive.lm2:8614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8614)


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

**Call shape [`mz_zip_get_archive_file_start_offset`](../archive.lm2#L10525):**

```lm2
archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
```

**C implementation:** [miniz_zip.c:4828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4828)

Source: [miniz_zip.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-248) · [LMX adapter: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:248 (miniz: mz_zip_get_archive_file_start_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-248) · [LMX adapter: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10520)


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

**Call shape [`mz_zip_get_archive_size`](../archive.lm2#L10530):**

```lm2
archive\miniz\mz_zip_get_archive_size(input_pZip)
```

**C implementation:** [miniz_zip.c:4821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4821)

Source: [miniz_zip.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-247) · [LMX adapter: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:247 (miniz: mz_zip_get_archive_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-247) · [LMX adapter: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10520)


<a id="method-capi_677316e56f9910b4"></a>
## `mz_zip_get_central_dir_size`

The current max supported size is <= MZ_UINT32_MAX.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_get_central_dir_size ( mz_zip_archive * pZip )
```

**Native result:** `size_t`.

**Call shape [`mz_zip_get_central_dir_size`](../archive.lm2#L10587):**

```lm2
archive\miniz\mz_zip_get_central_dir_size(input_pZip)
```

<a id="worked-capi_677316e56f9910b4"></a>
**LMX example · `mz_zip_get_central_dir_size`**

Compare the result of `mz_zip_get_central_dir_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := archive\miniz\mz_zip_get_central_dir_size(pZip)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [miniz_zip.c:4808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4808)

Source: [miniz_zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-289) · [LMX adapter: archive.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10581) · [miniz_zip.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-290) · [LMX adapter: archive.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10581)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:290 (miniz: mz_zip_get_central_dir_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-290) · [LMX adapter: archive.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10581)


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

**Call shape [`mz_zip_get_cfile`](../archive.lm2#L10577):**

```lm2
archive\miniz\mz_zip_get_cfile(input_pZip)
```

**C implementation:** [miniz_zip.c:4835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4835)

Source: [miniz_zip.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-249) · [LMX adapter: archive.lm2:10572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10572)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:249 (miniz: mz_zip_get_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-249) · [LMX adapter: archive.lm2:10572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10572)


<a id="method-capi_6df54e900dd639c6"></a>
## `mz_zip_get_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mz_err` | `mz_zip_error` | ZIP archive error enumeration to describe as text. † |

**LMX result type:** `const: @char`.

```c
MINIZ_EXPORT const char * mz_zip_get_error_string ( mz_zip_error mz_err )
```

**Native result:** `const char *`.

**Call shape [`mz_zip_get_error_string`](../archive.lm2#L10383):**

```lm2
archive\miniz\mz_zip_get_error_string(input_mz_err)
```

**C implementation:** [miniz_zip.c:4722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4722)

Source: [miniz_zip.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-260) · [LMX adapter: archive.lm2:10378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10378)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:260 (miniz: mz_zip_get_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-260) · [LMX adapter: archive.lm2:10378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10378)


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

**Call shape [`mz_zip_get_last_error`](../archive.lm2#L10544):**

```lm2
archive\miniz\mz_zip_get_last_error(input_pZip)
```

**C implementation:** [miniz_zip.c:4709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4709)

Source: [miniz_zip.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-259) · [LMX adapter: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:259 (miniz: mz_zip_get_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-259) · [LMX adapter: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10534)


<a id="method-capi_c95dbd979ed5591f"></a>
## `mz_zip_get_mode`

------------------- Misc utils

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_zip_mode`.

```c
MINIZ_EXPORT mz_zip_mode mz_zip_get_mode ( mz_zip_archive * pZip )
```

**Native result:** `mz_zip_mode`.

**Call shape [`mz_zip_get_mode`](../archive.lm2#L10559):**

```lm2
archive\miniz\mz_zip_get_mode(input_pZip)
```

**C implementation:** [miniz_zip.c:4673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4673)

Source: [miniz_zip.c:4671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4671) · [miniz_zip.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-241) · [LMX adapter: archive.lm2:10553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10553)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:241 (miniz: mz_zip_get_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-241) · [LMX adapter: archive.lm2:10553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10553)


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

**Call shape [`mz_zip_get_type`](../archive.lm2#L10568):**

```lm2
archive\miniz\mz_zip_get_type(input_pZip)
```

**C implementation:** [miniz_zip.c:4678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4678)

Source: [miniz_zip.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-242) · [LMX adapter: archive.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:242 (miniz: mz_zip_get_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-242) · [LMX adapter: archive.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10563)


<a id="method-capi_fc118c6b35ce121c"></a>
## `mz_zip_is_zip64`

A file is considered zip64 if it contained a zip64 end of central directory marker, or if it contained any zip64 extended file information fields in the central directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_is_zip64 ( mz_zip_archive * pZip )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_is_zip64`](../archive.lm2#L10486):**

```lm2
archive\miniz\mz_zip_is_zip64(input_pZip)
```

<details>
<summary>Details from the library documentation</summary>

Note: Just because the archive is not zip64 doesn't necessarily mean it doesn't have Zip64 extended information extra field, argh.

</details>

**C implementation:** [miniz_zip.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4800)

Source: [miniz_zip.c:4799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4799) · [miniz_zip.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-285) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473) · [miniz_zip.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-286) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:286 (miniz: mz_zip_is_zip64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-286) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)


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

**Call shape [`mz_zip_peek_last_error`](../archive.lm2#L10549):**

```lm2
archive\miniz\mz_zip_peek_last_error(input_pZip)
```

**C implementation:** [miniz_zip.c:4696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4696)

Source: [miniz_zip.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-257) · [LMX adapter: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:257 (miniz: mz_zip_peek_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-257) · [LMX adapter: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10534)


<a id="method-capi_cfe6ba38ba6a2fd1"></a>
## `mz_zip_read_archive_data`

Reads n bytes of raw archive data, starting at file offset file_ofs, to pBuf.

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

**Native result:** `size_t`.

**Call shape [`mz_zip_read_archive_data`](../archive.lm2#L9651):**

```lm2
archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
```

**C implementation:** [miniz_zip.c:4842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4842)

Source: [miniz_zip.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-251) · [LMX adapter: archive.lm2:9639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9639) · [miniz_zip.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-252) · [LMX adapter: archive.lm2:9639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9639)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:252 (miniz: mz_zip_read_archive_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-252) · [LMX adapter: archive.lm2:9639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9639)


<a id="method-capi_df964912ef8e0cf4"></a>
## `mz_zip_reader_end`

Ends archive reading, freeing all allocations, and closing the input archive file if mz_zip_reader_init_file() was used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_end ( mz_zip_archive * pZip )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_end`](../archive.lm2#L10493):**

```lm2
archive\miniz\mz_zip_reader_end(input_pZip)
```

**C implementation:** [miniz_zip.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1012)

Source: [miniz_zip.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-232) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473) · [miniz_zip.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-233) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:233 (miniz: mz_zip_reader_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-233) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)


<a id="method-capi_0a7e6b12cbd734fc"></a>
## `mz_zip_reader_extract_file_iter_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Name of the member selected within the ZIP archive. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@mz_zip_reader_extract_iter_state`.

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_file_iter_new ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Native result:** `mz_zip_reader_extract_iter_state *`.

**Call shape [`mz_zip_reader_extract_file_iter_new`](../archive.lm2#L9356):**

```lm2
archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
```

**C implementation:** [miniz_zip.c:2099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2099)

Source: [miniz_zip.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-313) · [LMX adapter: archive.lm2:9346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9346)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:313 (miniz: mz_zip_reader_extract_file_iter_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-313) · [LMX adapter: archive.lm2:9346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9346)


<a id="method-capi_3c403419bfe8ba2d"></a>
## `mz_zip_reader_extract_file_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Name of the member selected within the ZIP archive. † |
| `pCallback` | `mz_file_write_func` | Sink callback receiving extracted chunks with their output offset and byte count. † |
| `pOpaque` | `@` | Caller context passed unchanged to the extraction sink callback. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_callback ( mz_zip_archive * pZip , const char * pFilename , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_callback`](../archive.lm2#L9328):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
```

**C implementation:** [miniz_zip.c:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1962)

Source: [miniz_zip.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-309) · [LMX adapter: archive.lm2:9313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9313)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:309 (miniz: mz_zip_reader_extract_file_to_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-309) · [LMX adapter: archive.lm2:9313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9313)


<a id="method-capi_274a0399d14e2618"></a>
## `mz_zip_reader_extract_file_to_cfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_filename` | `const: @char` | Name of the member to extract from the ZIP directory. † |
| `pFile` | `@MZ_FILE` | Already open C FILE stream receiving extracted member bytes. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_cfile ( mz_zip_archive * pZip , const char * pArchive_filename , MZ_FILE * pFile , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_cfile`](../archive.lm2#L9438):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
```

**C implementation:** [miniz_zip.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2333)

Source: [miniz_zip.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-325) · [LMX adapter: archive.lm2:9426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:325 (miniz: mz_zip_reader_extract_file_to_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-325) · [LMX adapter: archive.lm2:9426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9426)


<a id="method-capi_d0ba2680377fa30b"></a>
## `mz_zip_reader_extract_file_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_filename` | `const: @char` | Name of the member to extract from the ZIP directory. † |
| `pDst_filename` | `const: @char` | Filesystem destination path for the extracted member. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_file ( mz_zip_archive * pZip , const char * pArchive_filename , const char * pDst_filename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_file`](../archive.lm2#L9145):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
```

**C implementation:** [miniz_zip.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2311)

Source: [miniz_zip.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-321) · [LMX adapter: archive.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9134)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:321 (miniz: mz_zip_reader_extract_file_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-321) · [LMX adapter: archive.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9134)


<a id="method-capi_256f055ca4bbe4ac"></a>
## `mz_zip_reader_extract_file_to_heap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Name of the member selected within the ZIP archive. † |
| `pSize` | `@size_t` | Receives the byte length of the returned extracted data. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * mz_zip_reader_extract_file_to_heap ( mz_zip_archive * pZip , const char * pFilename , size_t * pSize , mz_uint flags )
```

**Native result:** `void *`.

**Call shape [`mz_zip_reader_extract_file_to_heap`](../archive.lm2#L9534):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
```

**C implementation:** [miniz_zip.c:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1750)

Source: [miniz_zip.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-305) · [LMX adapter: archive.lm2:9522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:305 (miniz: mz_zip_reader_extract_file_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-305) · [LMX adapter: archive.lm2:9522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9522)


<a id="method-capi_d66a0a92147ec435"></a>
## `mz_zip_reader_extract_file_to_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Name of the member selected within the ZIP archive. † |
| `pBuf` | `@` | Destination memory receiving the extracted member bytes. † |
| `buf_size` | `size_t` | Capacity in bytes of the member extraction destination. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_file_to_mem`](../archive.lm2#L9493):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
```

**C implementation:** [miniz_zip.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1709)

Source: [miniz_zip.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-299) · [LMX adapter: archive.lm2:9479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9479)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:299 (miniz: mz_zip_reader_extract_file_to_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-299) · [LMX adapter: archive.lm2:9479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9479)


<a id="method-capi_8bfd2ca7927e2929"></a>
## `mz_zip_reader_extract_file_to_mem_no_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Name of the member selected within the ZIP archive. † |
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

**Call shape [`mz_zip_reader_extract_file_to_mem_no_alloc`](../archive.lm2#L9517):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

**C implementation:** [miniz_zip.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1696)

Source: [miniz_zip.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-295) · [LMX adapter: archive.lm2:9498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9498)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:295 (miniz: mz_zip_reader_extract_file_to_mem_no_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-295) · [LMX adapter: archive.lm2:9498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9498)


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

**Call shape [`mz_zip_reader_extract_iter_free`](../archive.lm2#L10607):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
```

**C implementation:** [miniz_zip.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2228)

Source: [miniz_zip.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-315) · [LMX adapter: archive.lm2:10601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10601)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:315 (miniz: mz_zip_reader_extract_iter_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-315) · [LMX adapter: archive.lm2:10601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10601)


<a id="method-capi_787cc5e02ce1c355"></a>
## `mz_zip_reader_extract_iter_new`

Extract a file iteratively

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

**Native result:** `mz_zip_reader_extract_iter_state *`.

**Call shape [`mz_zip_reader_extract_iter_new`](../archive.lm2#L9720):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
```

**C implementation:** [miniz_zip.c:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1971)

Source: [miniz_zip.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-311) · [LMX adapter: archive.lm2:9710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9710) · [miniz_zip.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-312) · [LMX adapter: archive.lm2:9710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9710)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:312 (miniz: mz_zip_reader_extract_iter_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-312) · [LMX adapter: archive.lm2:9710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9710)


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

**Call shape [`mz_zip_reader_extract_iter_read`](../archive.lm2#L9955):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
```

**C implementation:** [miniz_zip.c:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2111)

Source: [miniz_zip.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-314) · [LMX adapter: archive.lm2:9945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9945)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:314 (miniz: mz_zip_reader_extract_iter_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-314) · [LMX adapter: archive.lm2:9945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9945)


<a id="method-capi_a70757ed9760c2f4"></a>
## `mz_zip_reader_extract_to_callback`

Extracts a archive file using a callback function to output the file's data.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_callback`](../archive.lm2#L9690):**

```lm2
archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
```

**C implementation:** [miniz_zip.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1762)

Source: [miniz_zip.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-307) · [LMX adapter: archive.lm2:9674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9674) · [miniz_zip.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-308) · [LMX adapter: archive.lm2:9674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9674)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:308 (miniz: mz_zip_reader_extract_to_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-308) · [LMX adapter: archive.lm2:9674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9674)


<a id="method-capi_c50dc4a3c9cd1dc9"></a>
## `mz_zip_reader_extract_to_cfile`

Extracts a archive file starting at the current position in the destination FILE stream.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_cfile`](../archive.lm2#L9738):**

```lm2
archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
```

**C implementation:** [miniz_zip.c:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2320)

Source: [miniz_zip.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-323) · [LMX adapter: archive.lm2:9725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9725) · [miniz_zip.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-324) · [LMX adapter: archive.lm2:9725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9725)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:324 (miniz: mz_zip_reader_extract_to_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-324) · [LMX adapter: archive.lm2:9725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9725)


<a id="method-capi_1ef9142980cb1ef6"></a>
## `mz_zip_reader_extract_to_file`

This function only extracts files, not archive directory records.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |
| `pDst_filename` | `const: @char` | Filesystem destination path for the extracted member. † |
| `flags` | `mz_uint` | Extraction flags, including returning compressed data instead of inflating and name-lookup options where applicable. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_file ( mz_zip_archive * pZip , mz_uint file_index , const char * pDst_filename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_file`](../archive.lm2#L9669):**

```lm2
archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
```

**C implementation:** [miniz_zip.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2277)

Source: [miniz_zip.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-319) · [LMX adapter: archive.lm2:9656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9656) · [miniz_zip.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-320) · [LMX adapter: archive.lm2:9656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9656)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:320 (miniz: mz_zip_reader_extract_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-320) · [LMX adapter: archive.lm2:9656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9656)


<a id="method-capi_b6d82fc62d83f0ad"></a>
## `mz_zip_reader_extract_to_heap`

Returns NULL and sets the last error on failure.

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

**Native result:** `void *`.

**Call shape [`mz_zip_reader_extract_to_heap`](../archive.lm2#L9835):**

```lm2
archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
```

**C implementation:** [miniz_zip.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1714)

Source: [miniz_zip.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-303) · [LMX adapter: archive.lm2:9822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9822) · [miniz_zip.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-304) · [LMX adapter: archive.lm2:9822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9822)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:304 (miniz: mz_zip_reader_extract_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-304) · [LMX adapter: archive.lm2:9822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9822)


<a id="method-capi_5f7cff571d993140"></a>
## `mz_zip_reader_extract_to_mem`

Extracts a archive file to a memory buffer.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_mem`](../archive.lm2#L9758):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
```

**C implementation:** [miniz_zip.c:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1704)

Source: [miniz_zip.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-297) · [LMX adapter: archive.lm2:9743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9743) · [miniz_zip.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-298) · [LMX adapter: archive.lm2:9743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9743)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:298 (miniz: mz_zip_reader_extract_to_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-298) · [LMX adapter: archive.lm2:9743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9743)


<a id="method-capi_4557f8f117573eef"></a>
## `mz_zip_reader_extract_to_mem_no_alloc`

There must be at least enough room on the stack to store the inflator's state (~34KB or so).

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_extract_to_mem_no_alloc`](../archive.lm2#L9783):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

**C implementation:** [miniz_zip.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1691)

Source: [miniz_zip.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-293) · [LMX adapter: archive.lm2:9763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9763) · [miniz_zip.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-294) · [LMX adapter: archive.lm2:9763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9763)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:294 (miniz: mz_zip_reader_extract_to_mem_no_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-294) · [LMX adapter: archive.lm2:9763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9763)


<a id="method-capi_4eb6730c2964e017"></a>
## `mz_zip_reader_file_stat`

Returns detailed information about an archive file entry.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_file_stat`](../archive.lm2#L9817):**

```lm2
archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
```

**C implementation:** [miniz_zip.c:4871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4871)

Source: [miniz_zip.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-281) · [LMX adapter: archive.lm2:9806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9806) · [miniz_zip.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-282) · [LMX adapter: archive.lm2:9806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:282 (miniz: mz_zip_reader_file_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-282) · [LMX adapter: archive.lm2:9806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9806)


<a id="method-capi_50d8d4d64180a519"></a>
## `mz_zip_reader_get_filename`

Returns the number of bytes written to pFilename, or if filename_buf_size is 0 this function returns the number of bytes needed to fully store the filename.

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

**Native result:** `mz_uint`.

**Call shape [`mz_zip_reader_get_filename`](../archive.lm2#L9801):**

```lm2
archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
```

**C implementation:** [miniz_zip.c:4850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4850)

Source: [miniz_zip.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-272) · [LMX adapter: archive.lm2:9788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9788) · [miniz_zip.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-273) · [LMX adapter: archive.lm2:9788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9788)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:273 (miniz: mz_zip_reader_get_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-273) · [LMX adapter: archive.lm2:9788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9788)


<a id="method-capi_e7b8bf4625e1259b"></a>
## `mz_zip_reader_get_num_files`

Returns the total number of files in the archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_num_files ( mz_zip_archive * pZip )
```

**Native result:** `mz_uint`.

**Call shape [`mz_zip_reader_get_num_files`](../archive.lm2#L10516):**

```lm2
archive\miniz\mz_zip_reader_get_num_files(input_pZip)
```

**C implementation:** [miniz_zip.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4816)

Source: [miniz_zip.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-244) · [LMX adapter: archive.lm2:10510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10510) · [miniz_zip.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-245) · [LMX adapter: archive.lm2:10510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:245 (miniz: mz_zip_reader_get_num_files)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-245) · [LMX adapter: archive.lm2:10510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10510)


<a id="method-capi_e4c7bf92a2047e04"></a>
## `mz_zip_reader_init`

These functions read and validate the archive's central directory.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init`](../archive.lm2#L9634):**

```lm2
archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
```

**C implementation:** [miniz_zip.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1016)

Source: [miniz_zip.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-214) · [LMX adapter: archive.lm2:9623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9623) · [miniz_zip.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-215) · [LMX adapter: archive.lm2:9623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9623)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:215 (miniz: mz_zip_reader_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-215) · [LMX adapter: archive.lm2:9623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9623)


<a id="method-capi_7636df47a151009c"></a>
## `mz_zip_reader_init_cfile`

The FILE will NOT be closed when mz_zip_reader_end() is called.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_cfile`](../archive.lm2#L9881):**

```lm2
archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
```

**C implementation:** [miniz_zip.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1151)

Source: [miniz_zip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-228) · [LMX adapter: archive.lm2:9867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9867) · [miniz_zip.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-229) · [LMX adapter: archive.lm2:9867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9867)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:229 (miniz: mz_zip_reader_init_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-229) · [LMX adapter: archive.lm2:9867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9867)


<a id="method-capi_3d02419a21deb369"></a>
## `mz_zip_reader_init_file`

actual_archive_size is the true total size of the archive, which may be smaller than the file's actual size on disk. If zero the entire file is treated as the archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint32` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint32 flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_file`](../archive.lm2#L9373):**

```lm2
archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
```

**C implementation:** [miniz_zip.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1092)

Source: [miniz_zip.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-222) · [LMX adapter: archive.lm2:9361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9361) · [miniz_zip.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-223) · [LMX adapter: archive.lm2:9361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9361)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:223 (miniz: mz_zip_reader_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-223) · [LMX adapter: archive.lm2:9361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9361)


<a id="method-capi_0fa82d35d7c05e01"></a>
## `mz_zip_reader_init_file_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |
| `file_start_ofs` | `mz_uint64` | Byte offset in the file at which the ZIP archive begins. † |
| `archive_size` | `mz_uint64` | Archive extent in bytes; zero selects the available file extent. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags , mz_uint64 file_start_ofs , mz_uint64 archive_size )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_file_v2`](../archive.lm2#L9421):**

```lm2
archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
```

**C implementation:** [miniz_zip.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1097)

Source: [miniz_zip.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-224) · [LMX adapter: archive.lm2:9408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:224 (miniz: mz_zip_reader_init_file_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-224) · [LMX adapter: archive.lm2:9408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9408)


<a id="method-capi_292fc6aa020da570"></a>
## `mz_zip_reader_init_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pMem` | `const: @` | Input memory containing the complete ZIP archive. † |
| `size` | `size_t` | Total size in bytes of the ZIP archive being read or validated. † |
| `flags` | `mz_uint` | Reader initialization options, such as leaving the central directory unsorted and allowing simultaneous writes. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_mem ( mz_zip_archive * pZip , const void * pMem , size_t size , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_init_mem`](../archive.lm2#L9551):**

```lm2
archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
```

**C implementation:** [miniz_zip.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1044)

Source: [miniz_zip.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-217) · [LMX adapter: archive.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9539)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:217 (miniz: mz_zip_reader_init_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-217) · [LMX adapter: archive.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9539)


<a id="method-capi_32cb31bb1efc3d54"></a>
## `mz_zip_reader_is_file_a_directory`

MZ_TRUE if the archive file entry is a directory entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_a_directory ( mz_zip_archive * pZip , mz_uint file_index )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_is_file_a_directory`](../archive.lm2#L9564):**

```lm2
archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
```

**C implementation:** [miniz_zip.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1250)

Source: [miniz_zip.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-262) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556) · [miniz_zip.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-263) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:263 (miniz: mz_zip_reader_is_file_a_directory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-263) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556)


<a id="method-capi_68da552852528ac2"></a>
## `mz_zip_reader_is_file_encrypted`

MZ_TRUE if the file is encrypted/strong encrypted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_encrypted ( mz_zip_archive * pZip , mz_uint file_index )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_is_file_encrypted`](../archive.lm2#L9571):**

```lm2
archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
```

**C implementation:** [miniz_zip.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1200)

Source: [miniz_zip.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-265) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556) · [miniz_zip.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-266) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:266 (miniz: mz_zip_reader_is_file_encrypted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-266) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556)


<a id="method-capi_cb8be476965a67ec"></a>
## `mz_zip_reader_is_file_supported`

MZ_TRUE if the compression method is supported, and the file is not encrypted, and the file is not a compressed patch file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `file_index` | `mz_uint` | Zero-based member index in the ZIP central directory. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_supported ( mz_zip_archive * pZip , mz_uint file_index )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_is_file_supported`](../archive.lm2#L9579):**

```lm2
archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
```

**C implementation:** [miniz_zip.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1214)

Source: [miniz_zip.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-268) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556) · [miniz_zip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-269) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:269 (miniz: mz_zip_reader_is_file_supported)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-269) · [LMX adapter: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9556)


<a id="method-capi_84c7483c28731ef1"></a>
## `mz_zip_reader_locate_file`

Returns -1 if the file cannot be found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pName` | `const: @char` | Archive member name searched in the central directory. † |
| `pComment` | `const: @char` | Optional exact member comment used as an additional lookup condition. † |
| `flags` | `mz_uint` | Lookup flags selecting case-sensitive comparison and whether to ignore path components. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int mz_zip_reader_locate_file ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags )
```

**Native result:** `int`.

**Call shape [`mz_zip_reader_locate_file`](../archive.lm2#L9160):**

```lm2
archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
```

**C implementation:** [miniz_zip.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1470)

Source: [miniz_zip.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-277) · [LMX adapter: archive.lm2:9149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9149) · [miniz_zip.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-278) · [LMX adapter: archive.lm2:9149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:278 (miniz: mz_zip_reader_locate_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-278) · [LMX adapter: archive.lm2:9149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9149)


<a id="method-capi_f4f78a04726e62a3"></a>
## `mz_zip_reader_locate_file_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pName` | `const: @char` | Archive member name searched in the central directory. † |
| `pComment` | `const: @char` | Optional exact member comment used as an additional lookup condition. † |
| `flags` | `mz_uint` | Lookup flags selecting case-sensitive comparison and whether to ignore path components. † |
| `file_index` | `@mz_uint32` | Receives the central-directory index of the matching archive member. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_locate_file_v2 ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags , mz_uint32 * file_index )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_reader_locate_file_v2`](../archive.lm2#L9177):**

```lm2
archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
```

**C implementation:** [miniz_zip.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1479)

Source: [miniz_zip.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-279) · [LMX adapter: archive.lm2:9165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:279 (miniz: mz_zip_reader_locate_file_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-279) · [LMX adapter: archive.lm2:9165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9165)


<a id="method-capi_77f6932b6bb735b5"></a>
## `mz_zip_set_last_error`

Note that the m_last_error functionality is not thread safe.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `err_num` | `mz_zip_error` | Error enumeration stored as the archive last-error state. † |

**LMX result type:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_set_last_error ( mz_zip_archive * pZip , mz_zip_error err_num )
```

**Native result:** `mz_zip_error`.

**Call shape [`mz_zip_set_last_error`](../archive.lm2#L9848):**

```lm2
archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
```

**C implementation:** [miniz_zip.c:4683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4683)

Source: [miniz_zip.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-255) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9840) · [miniz_zip.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-256) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:256 (miniz: mz_zip_set_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-256) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9840)


<a id="method-capi_f8fbc6c1d3c1e544"></a>
## `mz_zip_validate_archive`

Validates an entire archive by calling mz_zip_validate_file() on each file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_archive ( mz_zip_archive * pZip , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_archive`](../archive.lm2#L9592):**

```lm2
archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
```

**C implementation:** [miniz_zip.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2566)

Source: [miniz_zip.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-343) · [LMX adapter: archive.lm2:9583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9583) · [miniz_zip.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-344) · [LMX adapter: archive.lm2:9583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:344 (miniz: mz_zip_validate_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-344) · [LMX adapter: archive.lm2:9583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9583)


<a id="method-capi_40fd7c8600304036"></a>
## `mz_zip_validate_file`

It also validates that each file can be successfully uncompressed unless the MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY is specified.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_file`](../archive.lm2#L9706):**

```lm2
archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
```

**C implementation:** [miniz_zip.c:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2351)

Source: [miniz_zip.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-340) · [LMX adapter: archive.lm2:9695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9695) · [miniz_zip.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-341) · [LMX adapter: archive.lm2:9695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9695)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:341 (miniz: mz_zip_validate_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-341) · [LMX adapter: archive.lm2:9695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9695)


<a id="method-capi_2b04a0b726419578"></a>
## `mz_zip_validate_file_archive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file_archive ( const char * pFilename , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_file_archive`](../archive.lm2#L8712):**

```lm2
archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
```

**C implementation:** [miniz_zip.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2658)

Source: [miniz_zip.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-349) · [LMX adapter: archive.lm2:8702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8702)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:349 (miniz: mz_zip_validate_file_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-349) · [LMX adapter: archive.lm2:8702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8702)


<a id="method-capi_6149d9992cf253b7"></a>
## `mz_zip_validate_mem_archive`

Misc utils/helpers, valid for ZIP reading or writing

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMem` | `const: @` | Input memory containing the complete ZIP archive. † |
| `size` | `size_t` | Total size in bytes of the ZIP archive being read or validated. † |
| `flags` | `mz_uint` | Validation options, including header-only checking and optional member-lookup consistency checks. † |
| `pErr` | `@mz_zip_error` | Optional output receiving the ZIP error code from the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_mem_archive ( const void * pMem , size_t size , mz_uint flags , mz_zip_error * pErr )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_validate_mem_archive`](../archive.lm2#L8788):**

```lm2
archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
```

**C implementation:** [miniz_zip.c:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2616)

Source: [miniz_zip.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-346) · [LMX adapter: archive.lm2:8775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8775) · [miniz_zip.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-347) · [LMX adapter: archive.lm2:8775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8775)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:347 (miniz: mz_zip_validate_mem_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-347) · [LMX adapter: archive.lm2:8775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8775)


<a id="method-capi_4b395dcb01a81447"></a>
## `mz_zip_writer_add_cfile`

Like mz_zip_writer_add_file(), except the file data is read from the specified FILE stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pSrc_file` | `@MZ_FILE` | Open C FILE stream supplying the member input bytes from its current position. † |
| `max_size` | `mz_uint64` | Upper bound in bytes on member data read from the source. † |
| `pFile_time` | `const: @MZ_TIME_T` | Optional modification time recorded for the new member. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `user_extra_data_local` | `const: @char` | Caller extra-field bytes inserted in the local member header. † |
| `user_extra_data_local_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_local`. † |
| `user_extra_data_central` | `const: @char` | Caller extra-field bytes inserted in the central-directory member header. † |
| `user_extra_data_central_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_central`. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_cfile ( mz_zip_archive * pZip , const char * pArchive_name , MZ_FILE * pSrc_file , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_cfile`](../archive.lm2#L9474):**

```lm2
archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**C implementation:** [miniz_zip.c:3925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3925)

Source: [miniz_zip.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-408) · [LMX adapter: archive.lm2:9443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9443) · [miniz_zip.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-409) · [LMX adapter: archive.lm2:9443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:409 (miniz: mz_zip_writer_add_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-409) · [LMX adapter: archive.lm2:9443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9443)


<a id="method-capi_9c7988bc4af24edd"></a>
## `mz_zip_writer_add_file`

level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pSrc_filename` | `const: @char` | Filesystem path of the source file whose contents are added as an archive member. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION. |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_file ( mz_zip_archive * pZip , const char * pArchive_name , const char * pSrc_filename , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_file`](../archive.lm2#L9129):**

```lm2
archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
```

**C implementation:** [miniz_zip.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3932)

Source: [miniz_zip.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-405) · [LMX adapter: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9110) · [miniz_zip.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-406) · [LMX adapter: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9110) · [miniz_zip.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-405) · [LMX adapter: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:406 (miniz: mz_zip_writer_add_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-406) · [LMX adapter: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9110)


<a id="method-capi_f8f87816cfd0bfa6"></a>
## `mz_zip_writer_add_from_zip_reader`

This function fully clones the source file's compressed data (no recompression), along with its full filename, extra data (it may add or modify the zip64 local header extra data field), and the optional descriptor following the compressed data.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_from_zip_reader`](../archive.lm2#L9897):**

```lm2
archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
```

<details>
<summary>Details from the library documentation</summary>

TODO: This func is now pretty freakin complex due to zip64, split it up?

</details>

**C implementation:** [miniz_zip.c:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4044)

Source: [miniz_zip.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4043) · [miniz_zip.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-415) · [LMX adapter: archive.lm2:9886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9886) · [miniz_zip.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-416) · [LMX adapter: archive.lm2:9886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9886)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:416 (miniz: mz_zip_writer_add_from_zip_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-416) · [LMX adapter: archive.lm2:9886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9886)


<a id="method-capi_ad54bcfb5a8e1925"></a>
## `mz_zip_writer_add_mem`

level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const: @` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `level_and_flags` | `mz_uint` | compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION. |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , mz_uint level_and_flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_mem`](../archive.lm2#L9269):**

```lm2
archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
```

<details>
<summary>Details from the library documentation</summary>

TODO: pArchive_name is a terrible name here!

</details>

**C implementation:** [miniz_zip.c:3081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3081)

Source: [miniz_zip.c:3080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3080) · [miniz_zip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-385) · [LMX adapter: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9252) · [miniz_zip.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-386) · [LMX adapter: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9252) · [miniz_zip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-385) · [LMX adapter: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:386 (miniz: mz_zip_writer_add_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-386) · [LMX adapter: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9252)

<a id="scenario-miniz-memory-zip"></a>
**Write and read a named ZIP entry in memory**

Create an in-memory ZIP and add config.txt containing “mode=offline”. Open the finished archive for reading and locate the entry by name.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"

MinizMemoryZip:
    return: int
    run:
        []char:
            payload := "mode=offline"
            entryName := "config.txt\0"
            missingName := "missing.txt\0"
        archive\miniz\mz_zip_archive: writer reader
        Standard\memset(@writer 0 sizeof(writer))
        Standard\memset(@reader 0 sizeof(reader))
        @: zipData := 0
        size_t: zipSize := 0
        if: archive\mz_zip_writer_init_heap(@writer 0 0) = 0
            return: 1
        int: ok := archive\mz_zip_writer_add_mem(@writer @entryName[0] @payload[0] 12 9)
        if: ok != 0
            ok := archive\mz_zip_writer_finalize_heap_archive(@writer @zipData @zipSize)
        int: closed := archive\mz_zip_writer_end(@writer)
        if: ok = 0 || closed = 0
            archive\mz_free(zipData)
            return: 1
        if: archive\mz_zip_reader_init_mem(@reader zipData zipSize 0) = 0
            archive\mz_free(zipData)
            return: 1
        int: index := archive\mz_zip_reader_locate_file(@reader @entryName[0] 0 0)
        [12]char: restored
        ok := index >= 0
        if: ok != 0
            ok := archive\mz_zip_reader_extract_to_mem(@reader index @restored[0] 12 0)
        if: ok != 0
            ok := Standard\memcmp(@restored[0] @payload[0] 12) = 0
        if: archive\mz_zip_reader_locate_file(@reader @missingName[0] 0 0) >= 0
            ok := 0
        closed := archive\mz_zip_reader_end(@reader)
        archive\mz_free(zipData)
        if: ok = 0 || closed = 0
            return: 1
        Standard\puts("miniz-memory-zip: ok")
        return: 0
```

The extracted 12 bytes match the input, and a missing filename is not found. The writer, reader and archive buffer are released separately.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_ef1b429c0f61b7f1"></a>
## `mz_zip_writer_add_mem_ex`

uncomp_size/uncomp_crc32 are only used if the MZ_ZIP_FLAG_COMPRESSED_DATA flag is specified.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const: @` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `uncomp_size` | `mz_uint64` | Original uncompressed byte length, used when the input is marked as already compressed. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 of the original uncompressed bytes, used for already-compressed input. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_mem_ex`](../archive.lm2#L9207):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
```

**C implementation:** [miniz_zip.c:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3260)

Source: [miniz_zip.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-389) · [LMX adapter: archive.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9182) · [miniz_zip.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-390) · [LMX adapter: archive.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9182)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:390 (miniz: mz_zip_writer_add_mem_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-390) · [LMX adapter: archive.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9182)


<a id="method-capi_c56c3269c554a3e3"></a>
## `mz_zip_writer_add_mem_ex_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `pBuf` | `const: @` | Input member bytes; already compressed only when MZ_ZIP_FLAG_COMPRESSED_DATA is selected. † |
| `buf_size` | `size_t` | Number of bytes supplied in the input member buffer. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `uncomp_size` | `mz_uint64` | Original uncompressed byte length, used when the input is marked as already compressed. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 of the original uncompressed bytes, used for already-compressed input. † |
| `last_modified` | `@MZ_TIME_T` | Optional modification time for the memory-backed member. † |
| `user_extra_data_local` | `const: @char` | Caller extra-field bytes inserted in the local member header. † |
| `user_extra_data_local_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_local`. † |
| `user_extra_data_central` | `const: @char` | Caller extra-field bytes inserted in the central-directory member header. † |
| `user_extra_data_central_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_central`. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex_v2 ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 , MZ_TIME_T * last_modified , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_mem_ex_v2`](../archive.lm2#L9247):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**C implementation:** [miniz_zip.c:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3266)

Source: [miniz_zip.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-393) · [LMX adapter: archive.lm2:9212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:393 (miniz: mz_zip_writer_add_mem_ex_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-393) · [LMX adapter: archive.lm2:9212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9212)


<a id="method-capi_dc9aa06dd54011f6"></a>
## `mz_zip_writer_add_read_buf_callback`

File data is supplied via a read callback function. User mz_zip_writer_add_(c)file to add a file directly.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pArchive_name` | `const: @char` | Name of the member inside the ZIP archive, distinct from the source or destination filesystem path. † |
| `read_callback` | `mz_file_read_func` | Source callback that reads member bytes at a requested byte offset into the supplied buffer. † |
| `callback_opaque` | `@` | Caller context forwarded to the member read callback. † |
| `max_size` | `mz_uint64` | Upper bound in bytes on member data read from the source. † |
| `pFile_time` | `const: @MZ_TIME_T` | Optional modification time recorded for the new member. † |
| `pComment` | `const: @` | Comment bytes stored for the new archive member. † |
| `comment_size` | `mz_uint16` | Length in bytes of the member comment. † |
| `level_and_flags` | `mz_uint` | Compression level combined with mz_zip_flags, including optional already-compressed input and filename/header choices. † |
| `user_extra_data_local` | `const: @char` | Caller extra-field bytes inserted in the local member header. † |
| `user_extra_data_local_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_local`. † |
| `user_extra_data_central` | `const: @char` | Caller extra-field bytes inserted in the central-directory member header. † |
| `user_extra_data_central_len` | `mz_uint` | Length or extent of the data referenced by `user_extra_data_central`. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_read_buf_callback ( mz_zip_archive * pZip , const char * pArchive_name , mz_file_read_func read_callback , void * callback_opaque , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_add_read_buf_callback`](../archive.lm2#L9308):**

```lm2
archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**C implementation:** [miniz_zip.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3552)

Source: [miniz_zip.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-398) · [LMX adapter: archive.lm2:9274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9274) · [miniz_zip.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-399) · [LMX adapter: archive.lm2:9274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9274)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:399 (miniz: mz_zip_writer_add_read_buf_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-399) · [LMX adapter: archive.lm2:9274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9274)


<a id="method-capi_20b479f72a9b9e72"></a>
## `mz_zip_writer_end`

Note for the archive to be valid, it *must* have been finalized before ending (this function will not do it for you).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_end ( mz_zip_archive * pZip )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_end`](../archive.lm2#L10500):**

```lm2
archive\miniz\mz_zip_writer_end(input_pZip)
```

**C implementation:** [miniz_zip.c:4519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4519)

Source: [miniz_zip.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-428) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473) · [miniz_zip.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-429) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:429 (miniz: mz_zip_writer_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-429) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)


<a id="method-capi_70e24b1555acbb44"></a>
## `mz_zip_writer_finalize_archive`

An archive must be manually finalized by calling this function for it to be valid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_archive ( mz_zip_archive * pZip )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_finalize_archive`](../archive.lm2#L10506):**

```lm2
archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
```

**C implementation:** [miniz_zip.c:4406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4406)

Source: [miniz_zip.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-420) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473) · [miniz_zip.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-421) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:421 (miniz: mz_zip_writer_finalize_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-421) · [LMX adapter: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10473)


<a id="method-capi_9aa063607a9573ca"></a>
## `mz_zip_writer_finalize_heap_archive`

The heap block will be allocated using the mz_zip_archive's alloc/realloc callbacks.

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

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_finalize_heap_archive`](../archive.lm2#L9912):**

```lm2
archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
```

**C implementation:** [miniz_zip.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4494)

Source: [miniz_zip.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-424) · [LMX adapter: archive.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9902) · [miniz_zip.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-425) · [LMX adapter: archive.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9902)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:425 (miniz: mz_zip_writer_finalize_heap_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-425) · [LMX adapter: archive.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9902)


<a id="method-capi_5d3c30f1d34ec896"></a>
## `mz_zip_writer_init`

The output is streamable, i.e. file_ofs in mz_file_write_func always increases only by n

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `existing_size` | `mz_uint64` | Initial byte extent already present before new ZIP records are written. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init ( mz_zip_archive * pZip , mz_uint64 existing_size )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init`](../archive.lm2#L9605):**

```lm2
archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
```

**C implementation:** [miniz_zip.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2859)

Source: [miniz_zip.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-361) · [LMX adapter: archive.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9597) · [miniz_zip.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-362) · [LMX adapter: archive.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9597)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:362 (miniz: mz_zip_writer_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-362) · [LMX adapter: archive.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9597)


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

**Call shape [`mz_zip_writer_init_cfile`](../archive.lm2#L9862):**

```lm2
archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
```

**C implementation:** [miniz_zip.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2966)

Source: [miniz_zip.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-371) · [LMX adapter: archive.lm2:9853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9853)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:371 (miniz: mz_zip_writer_init_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-371) · [LMX adapter: archive.lm2:9853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9853)


<a id="method-capi_67c431d4531c4df0"></a>
## `mz_zip_writer_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Number of leading bytes reserved before ZIP member records. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_file`](../archive.lm2#L9387):**

```lm2
archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
```

**C implementation:** [miniz_zip.c:2914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2914)

Source: [miniz_zip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-369) · [LMX adapter: archive.lm2:9378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9378)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:369 (miniz: mz_zip_writer_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-369) · [LMX adapter: archive.lm2:9378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9378)


<a id="method-capi_99d878f08204a54f"></a>
## `mz_zip_writer_init_file_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Number of leading bytes reserved before ZIP member records. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_file_v2`](../archive.lm2#L9403):**

```lm2
archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
```

**C implementation:** [miniz_zip.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2919)

Source: [miniz_zip.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-370) · [LMX adapter: archive.lm2:9392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:370 (miniz: mz_zip_writer_init_file_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-370) · [LMX adapter: archive.lm2:9392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9392)


<a id="method-capi_d5809562365996a8"></a>
## `mz_zip_writer_init_from_reader`

the archive is finalized the file's central directory will be hosed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader ( mz_zip_archive * pZip , const char * pFilename )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_from_reader`](../archive.lm2#L9105):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
```

**C implementation:** [miniz_zip.c:3075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3075)

Source: [miniz_zip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-379) · [LMX adapter: archive.lm2:9097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9097) · [miniz_zip.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-380) · [LMX adapter: archive.lm2:9097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9097)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:380 (miniz: mz_zip_writer_init_from_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-380) · [LMX adapter: archive.lm2:9097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9097)


<a id="method-capi_f3820213b9243617"></a>
## `mz_zip_writer_init_from_reader_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |
| `pFilename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `mz_uint` | Writer initialization options, including forcing ZIP64 and permitting reads of the output. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Native result:** `mz_bool`.

**Call shape [`mz_zip_writer_init_from_reader_v2`](../archive.lm2#L9342):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
```

**C implementation:** [miniz_zip.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2987)

Source: [miniz_zip.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-381) · [LMX adapter: archive.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9333)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:381 (miniz: mz_zip_writer_init_from_reader_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-381) · [LMX adapter: archive.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9333)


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

**Call shape [`mz_zip_writer_init_heap`](../archive.lm2#L9925):**

```lm2
archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
```

**C implementation:** [miniz_zip.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2892)

Source: [miniz_zip.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-365) · [LMX adapter: archive.lm2:9917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9917)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:365 (miniz: mz_zip_writer_init_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-365) · [LMX adapter: archive.lm2:9917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9917)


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

**Call shape [`mz_zip_writer_init_heap_v2`](../archive.lm2#L9940):**

```lm2
archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
```

**C implementation:** [miniz_zip.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2864)

Source: [miniz_zip.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-366) · [LMX adapter: archive.lm2:9930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9930)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:366 (miniz: mz_zip_writer_init_heap_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-366) · [LMX adapter: archive.lm2:9930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9930)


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

**Call shape [`mz_zip_writer_init_v2`](../archive.lm2#L9619):**

```lm2
archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
```

**C implementation:** [miniz_zip.c:2810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2810)

Source: [miniz_zip.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-363) · [LMX adapter: archive.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9610)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:363 (miniz: mz_zip_writer_init_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-363) · [LMX adapter: archive.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9610)


<a id="method-capi_0719b95f14a76238"></a>
## `mz_zip_zero_struct`

Important: This must be done before passing the struct to any mz_zip functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pZip` | `@mz_zip_archive` | ZIP archive object and its reader or writer state. † |

```c
MINIZ_EXPORT void mz_zip_zero_struct ( mz_zip_archive * pZip )
```

**Native result:** `void`.

**Call shape [`mz_zip_zero_struct`](../archive.lm2#L10596):**

```lm2
archive\miniz\mz_zip_zero_struct(input_pZip)
```

**C implementation:** [miniz_zip.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-959)

Source: [miniz_zip.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-238) · [LMX adapter: archive.lm2:10591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10591) · [miniz_zip.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-239) · [LMX adapter: archive.lm2:10591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10591)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:239 (miniz: mz_zip_zero_struct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-239) · [LMX adapter: archive.lm2:10591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10591)


<a id="method-capi_0b5571d1266fa001"></a>
## `tdefl_compress`

Compresses a block of data, consuming as much of the specified input buffer as possible, and writing as much compressed data to the specified output buffer as possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |
| `pIn_buf` | `const: @` | Uncompressed input bytes consumed by the DEFLATE compressor. † |
| `pIn_buf_size` | `@size_t` | Length or extent of the data referenced by `pIn_buf`. † |
| `pOut_buf` | `@` | Destination buffer for compressed bytes when callback output is not configured. † |
| `pOut_buf_size` | `@size_t` | Length or extent of the data referenced by `pOut_buf`. † |
| `flush` | `tdefl_flush` | TDEFL mode selecting continued input, synchronization, history reset or stream completion. † |

**LMX result type:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress ( tdefl_compressor * d , const void * pIn_buf , size_t * pIn_buf_size , void * pOut_buf , size_t * pOut_buf_size , tdefl_flush flush )
```

**Native result:** `tdefl_status`.

**Call shape [`tdefl_compress`](../archive.lm2#L9979):**

```lm2
archive\miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
```

**C implementation:** [miniz_tdef.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1266)

Source: [miniz_tdef.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-171) · [LMX adapter: archive.lm2:9960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9960) · [miniz_tdef.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-172) · [LMX adapter: archive.lm2:9960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9960)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:172 (miniz: tdefl_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-172) · [LMX adapter: archive.lm2:9960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9960)


<a id="method-capi_d0fc3ca227724ffa"></a>
## `tdefl_compress_buffer`

tdefl_compress_buffer() always consumes the entire input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@tdefl_compressor` | DEFLATE compressor state containing its LZ history, hash chains, Huffman tables, bit accumulator and output callback. † |
| `pIn_buf` | `const: @` | Uncompressed input bytes consumed by the DEFLATE compressor. † |
| `in_buf_size` | `size_t` | Number of uncompressed input bytes, all consumed by this callback-output helper. † |
| `flush` | `tdefl_flush` | TDEFL mode selecting continued input, synchronization, history reset or stream completion. † |

**LMX result type:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress_buffer ( tdefl_compressor * d , const void * pIn_buf , size_t in_buf_size , tdefl_flush flush )
```

**Native result:** `tdefl_status`.

**Call shape [`tdefl_compress_buffer`](../archive.lm2#L9998):**

```lm2
archive\miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
```

**C implementation:** [miniz_tdef.c:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1334)

Source: [miniz_tdef.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-175) · [LMX adapter: archive.lm2:9984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9984) · [miniz_tdef.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-176) · [LMX adapter: archive.lm2:9984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9984)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:176 (miniz: tdefl_compress_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-176) · [LMX adapter: archive.lm2:9984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9984)


<a id="method-capi_62a1477e58e0e8d6"></a>
## `tdefl_compress_mem_to_heap`

The caller must free() the returned block when it's no longer needed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrc_buf` | `const: @` | Pointer and size of source block to compress. (argument 1 of the source group `pSrc_buf, src_buf_len`). |
| `src_buf_len` | `size_t` | Pointer and size of source block to compress. (argument 2 of the source group `pSrc_buf, src_buf_len`). |
| `pOut_len` | `@size_t` | Receives the size in bytes of the allocated compressed output. † |
| `flags` | `int` | The max match finder probes (default is 128) logically OR'd against the above flags. Higher probes are slower but improve compression. |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tdefl_compress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

**Native result:** `void *`.

**Call shape [`tdefl_compress_mem_to_heap`](../archive.lm2#L8808):**

```lm2
archive\miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

**C implementation:** [miniz_tdef.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1433)

Source: [miniz_tdef.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-55) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793) · [miniz_tdef.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-56) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793) · [miniz_tdef.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-51) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793) · [miniz_tdef.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-50) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:56 (miniz: tdefl_compress_mem_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-56) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793)

<a id="scenario-miniz-raw-deflate"></a>
**Compress a raw DEFLATE stream**

Compress a 256-byte alternating pattern as raw DEFLATE, without a zlib header or ZIP directory.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"

MinizRawDeflate:
    return: int
    run:
        [256]uchar: input restored
        size_t: i := 0
        while: i < 256
            input[i] := 0xaa
            if: i % 2 != 0
                input[i] := 0x55
            i += 1
        size_t: packedSize := 0
        @: packed := archive\tdefl_compress_mem_to_heap(@input[0] 256 @packedSize 128)
        if: packed = 0
            return: 1
        size_t: decoded := archive\tinfl_decompress_mem_to_mem(@restored[0] 256 packed packedSize 0)
        archive\mz_free(packed)
        if: decoded != 256 || Standard\memcmp(@input[0] @restored[0] 256) != 0
            return: 1
        Standard\puts("miniz-raw-deflate: ok")
        return: 0
```

The low-level decoder restores exactly the original 256 bytes. Release the encoder-allocated buffer with mz_free.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.lm3&lang=en&ref=main#line-1)


<a id="method-capi_ac070b74ea31a6c0"></a>
## `tdefl_compress_mem_to_mem`

Returns 0 on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut_buf` | `@` | Destination buffer receiving the compressed DEFLATE or zlib stream. † |
| `out_buf_len` | `size_t` | Capacity in bytes of the compressed-output destination. † |
| `pSrc_buf` | `const: @` | Uncompressed source bytes to encode. † |
| `src_buf_len` | `size_t` | Number of uncompressed source bytes. † |
| `flags` | `int` | TDEFL options combining dictionary-search effort with zlib framing, checksum and parsing/Huffman choices. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t tdefl_compress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

**Native result:** `size_t`.

**Call shape [`tdefl_compress_mem_to_mem`](../archive.lm2#L9068):**

```lm2
archive\miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

**C implementation:** [miniz_tdef.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1448)

Source: [miniz_tdef.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-59) · [LMX adapter: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053) · [miniz_tdef.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-60) · [LMX adapter: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:60 (miniz: tdefl_compress_mem_to_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-60) · [LMX adapter: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053)


<a id="method-capi_f3be2dd189ecc18e"></a>
## `tdefl_compress_mem_to_output`

tdefl_compress_mem_to_output() compresses a block to an output stream. The above helpers use this function internally.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pBuf` | `const: @` | Uncompressed source bytes to encode. † |
| `buf_len` | `size_t` | Number of uncompressed source bytes. † |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Sink callback receiving compressed chunks and returning whether the bytes were accepted. † |
| `pPut_buf_user` | `@` | Caller context forwarded unchanged to the compressed-output callback. † |
| `flags` | `int` | TDEFL options combining dictionary-search effort with zlib framing, checksum and parsing/Huffman choices. † |

**LMX result type:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool tdefl_compress_mem_to_output ( const void * pBuf , size_t buf_len , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Native result:** `mz_bool`.

**Call shape [`tdefl_compress_mem_to_output`](../archive.lm2#L8842):**

```lm2
archive\miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
```

**C implementation:** [miniz_tdef.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1386)

Source: [miniz_tdef.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-78) · [LMX adapter: archive.lm2:8825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8825) · [miniz_tdef.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-79) · [LMX adapter: archive.lm2:8825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8825)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:79 (miniz: tdefl_compress_mem_to_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-79) · [LMX adapter: archive.lm2:8825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8825)


<a id="method-capi_3322e95e25579dd6"></a>
## `tdefl_compressor_alloc`

structure size and allocation mechanism.

### Arguments

No arguments.

**LMX result type:** `@tdefl_compressor`.

```c
MINIZ_EXPORT tdefl_compressor * tdefl_compressor_alloc ( void )
```

**Native result:** `tdefl_compressor *`.

**Call shape [`tdefl_compressor_alloc`](../archive.lm2#L10438):**

```lm2
archive\miniz\tdefl_compressor_alloc()
```

**C implementation:** [miniz_tdef.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1583)

Source: [miniz_tdef.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-190) · [LMX adapter: archive.lm2:10432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10432) · [miniz_tdef.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-191) · [LMX adapter: archive.lm2:10432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10432)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:191 (miniz: tdefl_compressor_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-191) · [LMX adapter: archive.lm2:10432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10432)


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

**Call shape [`tdefl_compressor_free`](../archive.lm2#L10637):**

```lm2
archive\miniz\tdefl_compressor_free(input_pComp)
```

**C implementation:** [miniz_tdef.c:1588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1588)

Source: [miniz_tdef.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-192) · [LMX adapter: archive.lm2:10632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10632)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:192 (miniz: tdefl_compressor_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-192) · [LMX adapter: archive.lm2:10632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10632)


<a id="method-capi_fe101b284fd175d5"></a>
## `tdefl_create_comp_flags_from_zip_params`

strategy may be either MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, or MZ_FIXED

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

**Native result:** `mz_uint`.

**Call shape [`tdefl_create_comp_flags_from_zip_params`](../archive.lm2#L8609):**

```lm2
archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
```

<details>
<summary>Details from the library documentation</summary>

level may actually range from [0,10] (10 is a "hidden" max level, where we want a bit more compression and it's fine if throughput to fall off a cliff on some files).

</details>

**C implementation:** [miniz_tdef.c:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1462)

Source: [miniz_tdef.c:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1461) · [miniz_tdef.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-184) · [LMX adapter: archive.lm2:8599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8599) · [miniz_tdef.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-185) · [LMX adapter: archive.lm2:8599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:185 (miniz: tdefl_create_comp_flags_from_zip_params)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-185) · [LMX adapter: archive.lm2:8599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8599)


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

**Call shape [`tdefl_get_adler32`](../archive.lm2#L10618):**

```lm2
archive\miniz\tdefl_get_adler32(input_d)
```

<a id="worked-capi_f35053ed03415d0f"></a>
**LMX example · `tdefl_get_adler32`**

Collect the inputs of `tdefl_get_adler32` in one method description.

```lm2
ReadTdeflGetAdler32:
    @archive\miniz\tdefl_compressor: d
    return: archive\miniz\mz_uint32
    run:
        return: archive\miniz\tdefl_get_adler32(d)
```

Calling `run` yields a `mz_uint32` value that another method of the same input type can receive.

**C implementation:** [miniz_tdef.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1381)

Source: [miniz_tdef.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-179) · [LMX adapter: archive.lm2:10612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10612)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:179 (miniz: tdefl_get_adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-179) · [LMX adapter: archive.lm2:10612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10612)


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

**Call shape [`tdefl_get_prev_return_status`](../archive.lm2#L10628):**

```lm2
archive\miniz\tdefl_get_prev_return_status(input_d)
```

**C implementation:** [miniz_tdef.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1376)

Source: [miniz_tdef.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-178) · [LMX adapter: archive.lm2:10622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10622)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:178 (miniz: tdefl_get_prev_return_status)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-178) · [LMX adapter: archive.lm2:10622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10622)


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

**Call shape [`tdefl_init`](../archive.lm2#L10016):**

```lm2
archive\miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
```

**C implementation:** [miniz_tdef.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1340)

Source: [miniz_tdef.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-168) · [LMX adapter: archive.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10003) · [miniz_tdef.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-169) · [LMX adapter: archive.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10003)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:169 (miniz: tdefl_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-169) · [LMX adapter: archive.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10003)


<a id="method-capi_8874763e3c9bfeae"></a>
## `tdefl_write_image_to_png_file_in_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pImage` | `const: @` | Input pixels as tightly packed 8-bit channels, with w × num_chans bytes per row. † |
| `w` | `int` | Image width in pixels. † |
| `h` | `int` | Image height in pixels. † |
| `num_chans` | `int` | Channels per pixel: 1 grayscale, 2 grayscale plus alpha, 3 RGB or 4 RGBA. † |
| `pLen_out` | `@size_t` | Receives the encoded PNG file length in bytes. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out )
```

**Native result:** `void *`.

**Call shape [`tdefl_write_image_to_png_file_in_memory`](../archive.lm2#L8728):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
```

**C implementation:** [miniz_tdef.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1573)

Source: [miniz_tdef.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-73) · [LMX adapter: archive.lm2:8717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8717)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:73 (miniz: tdefl_write_image_to_png_file_in_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-73) · [LMX adapter: archive.lm2:8717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8717)


<a id="method-capi_cb266e447308f882"></a>
## `tdefl_write_image_to_png_file_in_memory_ex`

The caller must mz_free() the returned heap block (which will typically be larger than *pLen_out) when it's no longer needed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pImage` | `const: @` | Input pixels as tightly packed 8-bit channels, with w × num_chans bytes per row. † |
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

**Native result:** `void *`.

**Call shape [`tdefl_write_image_to_png_file_in_memory_ex`](../archive.lm2#L8750):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
```

<details>
<summary>Details from the library documentation</summary>

Simple PNG writer function by Alex Evans, 2011. Released into the public domain: https://gist.github.com/908299, more context at
http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.
This is actually a modification of Alex's original code so PNG files generated by this function pass pngcheck.

</details>

**C implementation:** [miniz_tdef.c:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1490)

Source: [miniz_tdef.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1487) · [miniz_tdef.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-71) · [LMX adapter: archive.lm2:8733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8733) · [miniz_tdef.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-72) · [LMX adapter: archive.lm2:8733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8733)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:72 (miniz: tdefl_write_image_to_png_file_in_memory_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-72) · [LMX adapter: archive.lm2:8733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8733)


<a id="method-capi_226335b40e2a1184"></a>
## `tinfl_decompress`

This is a universal API, i.e. it can be used as a building block to build any desired higher level decompression API. In the limit case, it can be called once per every byte input or output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@tinfl_decompressor` | Inflater state with bit-buffer position, Huffman decoding tables, dictionary-distance state and checksum. † |
| `pIn_buf_next` | `const: @mz_uint8` | Next compressed input bytes of the DEFLATE or zlib stream. † |
| `pIn_buf_size` | `@size_t` | Available input byte count on entry; receives the number of bytes consumed. † |
| `pOut_buf_start` | `@mz_uint8` | Start of the output/dictionary storage used to resolve backward DEFLATE references. † |
| `pOut_buf_next` | `@mz_uint8` | Next output position within the output/dictionary buffer. † |
| `pOut_buf_size` | `@size_t` | Writable output byte count on entry; receives the number of bytes produced. † |
| `decomp_flags` | `const: mz_uint32` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `tinfl_status`.

```c
MINIZ_EXPORT tinfl_status tinfl_decompress ( tinfl_decompressor * r , const mz_uint8 * pIn_buf_next , size_t * pIn_buf_size , mz_uint8 * pOut_buf_start , mz_uint8 * pOut_buf_next , size_t * pOut_buf_size , const mz_uint32 decomp_flags )
```

**Native result:** `tinfl_status`.

**Call shape [`tinfl_decompress`](../archive.lm2#L10042):**

```lm2
archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
```

**C implementation:** [miniz_tinfl.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-187)

Source: [miniz_tinfl.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-103) · [LMX adapter: archive.lm2:10021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10021) · [miniz_tinfl.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-104) · [LMX adapter: archive.lm2:10021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10021)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_b0f0f190f13e9c21"></a>
## `tinfl_decompress_mem_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIn_buf` | `const: @` | Next compressed input bytes of the DEFLATE or zlib stream. † |
| `pIn_buf_size` | `@size_t` | Length or extent of the data referenced by `pIn_buf`. † |
| `pPut_buf_func` | `tinfl_put_buf_func_ptr` | Sink callback receiving decompressed chunks from the internal output buffer. † |
| `pPut_buf_user` | `@` | Caller context passed unchanged to the decompressed-output callback. † |
| `flags` | `int` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `int`.

```c
MINIZ_EXPORT int tinfl_decompress_mem_to_callback ( const void * pIn_buf , size_t * pIn_buf_size , tinfl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Native result:** `int`.

**Call shape [`tinfl_decompress_mem_to_callback`](../archive.lm2#L8770):**

```lm2
archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
```

**C implementation:** [miniz_tinfl.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-729)

Source: [miniz_tinfl.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-42) · [LMX adapter: archive.lm2:8755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8755)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_09ce39c7fe43d743"></a>
## `tinfl_decompress_mem_to_heap`

The caller must call mz_free() on the returned block when it's no longer needed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrc_buf` | `const: @` | Pointer and size of the Deflate or zlib source data to decompress. (argument 1 of the source group `pSrc_buf, src_buf_len`). |
| `src_buf_len` | `size_t` | Pointer and size of the Deflate or zlib source data to decompress. (argument 2 of the source group `pSrc_buf, src_buf_len`). |
| `pOut_len` | `@size_t` | Receives the decompressed output length in bytes. † |
| `flags` | `int` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `@`.

```c
MINIZ_EXPORT void * tinfl_decompress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

**Native result:** `void *`.

**Call shape [`tinfl_decompress_mem_to_heap`](../archive.lm2#L8820):**

```lm2
archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

<details>
<summary>Details from the library documentation</summary>

Higher level helper functions.

</details>

**C implementation:** [miniz_tinfl.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-682)

Source: [miniz_tinfl.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-681) · [miniz_tinfl.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-31) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793) · [miniz_tinfl.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-32) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793) · [miniz_tinfl.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-27) · [LMX adapter: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_5dc36e2519671f9d"></a>
## `tinfl_decompress_mem_to_mem`

Returns TINFL_DECOMPRESS_MEM_TO_MEM_FAILED on failure, or the number of bytes written on success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut_buf` | `@` | Destination buffer for decompressed bytes. † |
| `out_buf_len` | `size_t` | Capacity in bytes of the decompressed-output buffer. † |
| `pSrc_buf` | `const: @` | Input bytes containing the compressed DEFLATE or zlib stream. † |
| `src_buf_len` | `size_t` | Size in bytes of the compressed input. † |
| `flags` | `int` | TINFL options controlling zlib framing, whether more input follows, output-buffer wrapping and Adler-32 computation. † |

**LMX result type:** `size_t`.

```c
MINIZ_EXPORT size_t tinfl_decompress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

**Native result:** `size_t`.

**Call shape [`tinfl_decompress_mem_to_mem`](../archive.lm2#L9079):**

```lm2
archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

**C implementation:** [miniz_tinfl.c:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-720)

Source: [miniz_tinfl.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-35) · [LMX adapter: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053) · [miniz_tinfl.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-37) · [LMX adapter: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_1e8a58f36d12c21b"></a>
## `tinfl_decompressor_alloc`

structure size and allocation mechanism.

### Arguments

No arguments.

**LMX result type:** `@tinfl_decompressor`.

```c
MINIZ_EXPORT tinfl_decompressor * tinfl_decompressor_alloc ( void )
```

**Native result:** `tinfl_decompressor *`.

**Call shape [`tinfl_decompressor_alloc`](../archive.lm2#L10447):**

```lm2
archive\miniz\tinfl_decompressor_alloc()
```

**C implementation:** [miniz_tinfl.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-760)

Source: [miniz_tinfl.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-50) · [LMX adapter: archive.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10441) · [miniz_tinfl.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-51) · [LMX adapter: archive.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10441)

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

**Call shape [`tinfl_decompressor_free`](../archive.lm2#L10647):**

```lm2
archive\miniz\tinfl_decompressor_free(input_pDecomp)
```

**C implementation:** [miniz_tinfl.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-768)

Source: [miniz_tinfl.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-52) · [LMX adapter: archive.lm2:10642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10642)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_604230d50754f693"></a>
## `uncompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `source_len` | `mz_ulong` | Compressed source size in bytes. † |

**LMX result type:** `int`.

```c
static int uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Native result:** `int`.

**Call shape [`uncompress`](../archive.lm2#L10084):**

```lm2
archive\miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Implementation in header:** [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

Source: [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:567 (miniz: uncompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567) · [LMX adapter: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)


<a id="method-capi_33dafdf976016d37"></a>
## `uncompress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@uchar` | Destination storage for the operation result. † |
| `pDest_len` | `@mz_ulong` | Length or extent of the data referenced by `pDest`. † |
| `pSource` | `const: @uchar` | Source data used by the operation. † |
| `pSource_len` | `@mz_ulong` | Length or extent of the data referenced by `pSource`. † |

**LMX result type:** `int`.

```c
static int uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Native result:** `int`.

**Call shape [`uncompress2`](../archive.lm2#L10137):**

```lm2
archive\miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

**Implementation in header:** [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572) · [LMX adapter: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

Source: [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572) · [LMX adapter: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:572 (miniz: uncompress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572) · [LMX adapter: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)


<a id="method-capi_60cab15d4f2f811e"></a>
## `zError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Miniz/zlib-style status code to translate into an error string. † |

**LMX result type:** `const: @char`.

```c
static const char * zError ( int err )
```

**Native result:** `const char *`.

**Call shape [`zError`](../archive.lm2#L8595):**

```lm2
archive\miniz\zError(input_err)
```

**Implementation in header:** [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591) · [LMX adapter: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8584)

Source: [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591) · [LMX adapter: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8584)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:591 (miniz: zError)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591) · [LMX adapter: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8584)
