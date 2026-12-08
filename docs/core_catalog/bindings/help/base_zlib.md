# base:zlib — method reference

Pinned source version: `1.4`. License: zlib; LICENSE retained.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_8a8201965bb8d0b4"></a>
## `adler32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `adler` | `uLong` | Checksum accumulated before processing this byte block; use the algorithm's initial value for the first block. † |
| `buf` | `@const_Bytef` | Bytes added to the checksum; a null buffer requests its initial value. † |
| `len` | `uInt` | Number of input bytes included in the checksum update. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32 ( uLong adler , const Bytef * buf , uInt len )
```

These functions are not related to compression but are exported anyway because they might be useful in applications using the compression library.

**Native result:** `uLong`.

**Call shape [`adler32`](../archive.lm2#L12586):**

```lm2
archive\zlib\adler32(input_adler input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [adler32.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-128)

Source: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_dcae325360586b57"></a>
## `adler32_combine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uLong` | Checksum of the first byte sequence in the concatenation. † |
| `arg2` | `uLong` | Checksum of the second byte sequence appended after the first. † |
| `arg3` | `z_off_t` | Length in bytes of the second sequence whose checksum is being combined. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32_combine ( uLong , uLong , z_off_t )
```

**Native result:** `uLong`.

**Call shape [`adler32_combine`](../archive.lm2#L12669):**

```lm2
archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [adler32.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-158)

Source: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030) · [adler32.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L158)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_6f13e96144726dd7"></a>
## `adler32_combine64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uLong` | Checksum of the first byte sequence in the concatenation. † |
| `arg2` | `uLong` | Checksum of the second byte sequence appended after the first. † |
| `arg3` | `z_off64_t` | Length in bytes of the second sequence whose checksum is being combined. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32_combine64 ( uLong , uLong , z_off64_t )
```

**Native result:** `uLong`.

**Call shape [`adler32_combine64`](../archive.lm2#L12648):**

```lm2
archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [adler32.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-162)

Source: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993) · [adler32.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L162)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_7c929f7e26849776"></a>
## `adler32_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `adler` | `uLong` | Checksum accumulated before processing this byte block; use the algorithm's initial value for the first block. † |
| `buf` | `@const_Bytef` | Bytes added to the checksum; a null buffer requests its initial value. † |
| `len` | `z_size_t` | Number of input bytes included in the checksum update. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT adler32_z ( uLong adler , const Bytef * buf , z_size_t len )
```

Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum. An Adler-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the checksum.

An Adler-32 checksum is almost as reliable as a CRC-32 but can be computed
much faster.

Usage example:

uLong adler = adler32(0L, Z_NULL, 0);

while (read_buffer(buffer, length) != EOF) {
adler = adler32(adler, buffer, length);
}
if (adler != original_adler) error();

**Native result:** `uLong`.

**Call shape [`adler32_z`](../archive.lm2#L12617):**

```lm2
archive\zlib\adler32_z(input_adler input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [adler32.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-61)

Source: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_f8a226c7916c7675"></a>
## `compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@uLongf` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `uLong` | Length or extent of the data referenced by `source`. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT compress ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen )
```

The following utility functions are implemented on top of the basic stream-oriented functions. To simplify the interface, some default options are assumed (compression level and memory usage, standard memory allocation functions). The source code of these utility functions can be modified if you need special options. The _z versions of the functions use the size_t type for lengths. Note that a long is 32 bits on Windows.

**Native result:** `int`.

**Call shape [`compress`](../archive.lm2#L12473):**

```lm2
archive\zlib\compress(input_dest input_destLen input_source input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-82)

Source: [zlib.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1266) · [zlib.h:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1275)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_0732eecb50673d02"></a>
## `compress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@uLongf` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `uLong` | Length or extent of the data referenced by `source`. † |
| `level` | `int` | Compression effort level, including Z_DEFAULT_COMPRESSION; higher levels generally spend more work finding matches. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT compress2 ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen , int level )
```

Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer. Upon entry, destLen is the total size of the destination buffer, which must be at least the value returned by compressBound(sourceLen). Upon exit, destLen is the actual size of the compressed data. compress() is equivalent to compress2() with a level parameter of Z_DEFAULT_COMPRESSION.

compress returns Z_OK if success, Z_MEM_ERROR if there was not
enough memory, Z_BUF_ERROR if there was not enough room in the output
buffer.

**Native result:** `int`.

**Call shape [`compress2`](../archive.lm2#L12505):**

```lm2
archive\zlib\compress2(input_dest input_destLen input_source input_sourceLen input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-67)

Source: [zlib.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1279) · [zlib.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1292)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_8efb72d423249d2d"></a>
## `compress2_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@z_size_t` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `z_size_t` | Length or extent of the data referenced by `source`. † |
| `level` | `int` | Compression effort level, including Z_DEFAULT_COMPRESSION; higher levels generally spend more work finding matches. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT compress2_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen , int level )
```

=========================================================================== Compresses the source buffer into the destination buffer. The level parameter has the same meaning as in deflateInit. sourceLen is the byte length of the source buffer. Upon entry, destLen is the total size of the destination buffer, which must be at least 0.1% larger than sourceLen plus 12 bytes. Upon exit, destLen is the actual size of the compressed buffer.

compress2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_BUF_ERROR if there was not enough room in the output buffer,
Z_STREAM_ERROR if the level parameter is invalid.

The _z versions of the functions take size_t length arguments.

**Native result:** `int`.

**Call shape [`compress2_z`](../archive.lm2#L12570):**

```lm2
archive\zlib\compress2_z(input_dest input_destLen input_source input_sourceLen input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-24)

Source: [compress.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/compress.c#L11) · [zlib.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1295)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_c96172ff21b7735e"></a>
## `compressBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sourceLen` | `uLong` | Uncompressed input length in bytes for which a worst-case output size is calculated. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT compressBound ( uLong sourceLen )
```

Compresses the source buffer into the destination buffer. The level parameter has the same meaning as in deflateInit. sourceLen is the byte length of the source buffer. Upon entry, destLen is the total size of the destination buffer, which must be at least the value returned by compressBound(sourceLen). Upon exit, destLen is the actual size of the compressed data.

compress2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_BUF_ERROR if there was not enough room in the output buffer,
Z_STREAM_ERROR if the level parameter is invalid.

**Native result:** `uLong`.

**Call shape [`compressBound`](../archive.lm2#L13183):**

```lm2
archive\zlib\compressBound(input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-96)

Source: [zlib.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1298) · [zlib.h:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1311)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_c30b04673b66d467"></a>
## `compressBound_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sourceLen` | `z_size_t` | Uncompressed input length in bytes for which a worst-case output size is calculated. † |

**LMX result type:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT compressBound_z ( z_size_t sourceLen )
```

=========================================================================== If the default memLevel or windowBits for deflateInit() is changed, then this function needs to be updated.

**Native result:** `z_size_t`.

**Call shape [`compressBound_z`](../archive.lm2#L13295):**

```lm2
archive\zlib\compressBound_z(input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-91)

Source: [compress.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/compress.c#L87) · [zlib.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1312)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_a9a44b5bf4e2afda"></a>
## `compress_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@z_size_t` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `z_size_t` | Length or extent of the data referenced by `source`. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT compress_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen )
```

**Native result:** `int`.

**Call shape [`compress_z`](../archive.lm2#L12541):**

```lm2
archive\zlib\compress_z(input_dest input_destLen input_source input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-77)

Source: [zlib.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1277)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_339deaaf0dc42c50"></a>
## `crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `uLong` | Checksum accumulated before processing this byte block; use the algorithm's initial value for the first block. † |
| `buf` | `@const_Bytef` | Bytes added to the checksum; a null buffer requests its initial value. † |
| `len` | `uInt` | Number of input bytes included in the checksum update. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32 ( uLong crc , const Bytef * buf , uInt len )
```

ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

Combine two Adler-32 checksums into one.  For two sequences of bytes, seq1
and seq2 with lengths len1 and len2, Adler-32 checksums were calculated for
each, adler1 and adler2.  adler32_combine() returns the Adler-32 checksum of
seq1 and seq2 concatenated, requiring only adler1, adler2, and len2.  Note
that the z_off_t type (like off_t) is a signed integer.  If len2 is
negative, the result has no meaning or utility.

**Native result:** `uLong`.

**Call shape [`crc32`](../archive.lm2#L12600):**

```lm2
archive\zlib\crc32(input_crc input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [crc32.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-946)

Source: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_1ed8b56517cc7169"></a>
## `crc32_combine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uLong` | Checksum of the first byte sequence in the concatenation. † |
| `arg2` | `uLong` | Checksum of the second byte sequence appended after the first. † |
| `arg3` | `z_off_t` | Length in bytes of the second sequence whose checksum is being combined. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine ( uLong , uLong , z_off_t )
```

**Native result:** `uLong`.

**Call shape [`crc32_combine`](../archive.lm2#L12676):**

```lm2
archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [crc32.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-981)

Source: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031) · [crc32.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L981)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_a41f845b98b94ab5"></a>
## `crc32_combine64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uLong` | Checksum of the first byte sequence in the concatenation. † |
| `arg2` | `uLong` | Checksum of the second byte sequence appended after the first. † |
| `arg3` | `z_off64_t` | Length in bytes of the second sequence whose checksum is being combined. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine64 ( uLong , uLong , z_off64_t )
```

**Native result:** `uLong`.

**Call shape [`crc32_combine64`](../archive.lm2#L12655):**

```lm2
archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [crc32.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-976)

Source: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994) · [crc32.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L976)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_1edb3d5c722d3869"></a>
## `crc32_combine_gen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_off_t` | Length in bytes of the second sequence whose checksum is being combined. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine_gen ( z_off_t )
```

**Native result:** `uLong`.

**Call shape [`crc32_combine_gen`](../archive.lm2#L13273):**

```lm2
archive\zlib\crc32_combine_gen(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [crc32.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-964)

Source: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032) · [crc32.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L964)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_593e8de0636544ff"></a>
## `crc32_combine_gen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_off64_t` | Length in bytes of the second sequence whose checksum is being combined. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine_gen64 ( z_off64_t )
```

**Native result:** `uLong`.

**Call shape [`crc32_combine_gen64`](../archive.lm2#L13253):**

```lm2
archive\zlib\crc32_combine_gen64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [crc32.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-954)

Source: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995) · [crc32.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L954)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_b5abdd00091862fc"></a>
## `crc32_combine_op`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc1` | `uLong` | Checksum of the first byte sequence in the concatenation. † |
| `crc2` | `uLong` | Checksum of the second byte sequence appended after the first. † |
| `op` | `uLong` | CRC combination operator previously generated for the second sequence length. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_combine_op ( uLong crc1 , uLong crc2 , uLong op )
```

ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

Return the operator corresponding to length len2, to be used with
crc32_combine_op(). len2 must be non-negative, otherwise zero is returned.

**Native result:** `uLong`.

**Call shape [`crc32_combine_op`](../archive.lm2#L13170):**

```lm2
archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [crc32.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-969)

Source: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_b0e53a585b0dc546"></a>
## `crc32_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `uLong` | Checksum accumulated before processing this byte block; use the algorithm's initial value for the first block. † |
| `buf` | `@const_Bytef` | Bytes added to the checksum; a null buffer requests its initial value. † |
| `len` | `z_size_t` | Number of input bytes included in the checksum update. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT crc32_z ( uLong crc , const Bytef * buf , z_size_t len )
```

Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32. A CRC-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the crc. Pre- and post-conditioning (one's complement) is performed within this function so it shouldn't be done by the application.

Usage example:

uLong crc = crc32(0L, Z_NULL, 0);

while (read_buffer(buffer, length) != EOF) {
crc = crc32(crc, buffer, length);
}
if (crc != original_crc) error();

**Native result:** `uLong`.

**Call shape [`crc32_z`](../archive.lm2#L12634):**

```lm2
archive\zlib\crc32_z(input_crc input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [crc32.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-508) · [crc32.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-626)

Source: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_7ab0247d4e073e7f"></a>
## `deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `flush` | `int` | Z_* flush or completion mode controlling how the current stream operation stops or emits pending data. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflate ( z_streamp strm , int flush )
```

ZEXTERN int ZEXPORT deflateInit(z_streamp strm, int level);

Initializes the internal stream state for compression.  The fields
zalloc, zfree and opaque must be initialized before by the caller.  If
zalloc and zfree are set to Z_NULL, deflateInit updates them to use default
allocation functions.  total_in, total_out, adler, and msg are initialized.

The compression level must be Z_DEFAULT_COMPRESSION, or between 0 and 9:
1 gives best speed, 9 gives best compression, 0 gives no compression at all
(the input data is simply copied a block at a time).  Z_DEFAULT_COMPRESSION
requests a default compromise between speed and compression (currently
equivalent to level 6).

deflateInit returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_STREAM_ERROR if level is not a valid compression level, or
Z_VERSION_ERROR if the zlib library version (zlib_version) is incompatible
with the version assumed by the caller (ZLIB_VERSION).  msg is set to null
if there is no error message.  deflateInit does not perform any compression:
this will be done by deflate().

**Native result:** `int`.

**Call shape [`deflate`](../archive.lm2#L12803):**

```lm2
archive\zlib\deflate(input_strm input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:1000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1000)

Source: [zlib.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L231) · [zlib.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L254)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_2f397ebbe75c4840"></a>
## `deflateBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `sourceLen` | `uLong` | Uncompressed input length in bytes for which a worst-case output size is calculated. † |

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT deflateBound ( z_streamp strm , uLong sourceLen )
```

Fine tune deflate's internal compression parameters. This should only be used by someone who understands the algorithm used by zlib's deflate for searching for the best matching string, and even then only by the most fanatic optimizer trying to squeeze out the last compressed bit for their specific input data. Read the deflate.c source code for the meaning of the max_lazy, good_length, nice_length, and max_chain parameters.

deflateTune() can be called after deflateInit() or deflateInit2(), and
returns Z_OK on success, or Z_STREAM_ERROR for an invalid deflate stream.

**Native result:** `uLong`.

**Call shape [`deflateBound`](../archive.lm2#L13081):**

```lm2
archive\zlib\deflateBound(input_strm input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-948)

Source: [zlib.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L758) · [zlib.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_e2879a1aa3425556"></a>
## `deflateBound_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `sourceLen` | `z_size_t` | Uncompressed input length in bytes for which a worst-case output size is calculated. † |

**LMX result type:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT deflateBound_z ( z_streamp strm , z_size_t sourceLen )
```

========================================================================= For the default windowBits of 15 and memLevel of 8, this function returns a close to exact, as well as small, upper bound on the compressed size. This is an expansion of ~0.03%, plus a small constant.

For any setting other than those defaults for windowBits and memLevel, one
of two worst case bounds is returned. This is at most an expansion of ~4% or
~13%, plus a small constant.

Both the 0.03% and 4% derive from the overhead of stored blocks. The first
one is for stored blocks of 16383 bytes (memLevel == 8), whereas the second
is for stored blocks of 127 bytes (the worst case memLevel == 1). The
expansion results from five bytes of header for each stored block.

The larger expansion of 13% results from a window size less than or equal to
the symbols buffer size (windowBits <= memLevel + 7). In that case some of
the data being compressed may have slid out of the sliding window, impeding
a stored block from being emitted. Then the only choice is a fixed or
dynamic block, where a fixed block limits the maximum expansion to 9 bits
per 8-bit byte, plus 10 bits for every block. The smallest block size for
which this can occur is 255 (memLevel == 2).

Shifts are used to approximate divisions, for speed.

**Native result:** `z_size_t`.

**Call shape [`deflateBound_z`](../archive.lm2#L13096):**

```lm2
archive\zlib\deflateBound_z(input_strm input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-875)

Source: [deflate.c:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/deflate.c#L851) · [zlib.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L771)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_e82eb228d2f5d3e6"></a>
## `deflateCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `source` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateCopy ( z_streamp dest , z_streamp source )
```

Returns the sliding dictionary being maintained by deflate. dictLength is set to the number of bytes in the dictionary, and that many bytes are copied to dictionary. dictionary must have enough space, where 32768 bytes is always enough. If deflateGetDictionary() is called with dictionary equal to Z_NULL, then only the dictionary length is returned, and nothing is copied. Similarly, if dictLength is Z_NULL, then it is not set.

deflateGetDictionary() may return a length less than the window size, even
when more than the window size in input has been provided. It may return up
to 258 bytes less in that case, due to how zlib's implementation of deflate
manages the sliding window and lookahead for matches, where matches can be
up to 258 bytes long. If the application needs the last window-size bytes of
input, then that would need to be saved by the application outside of zlib.

deflateGetDictionary returns Z_OK on success, or Z_STREAM_ERROR if the
stream state is inconsistent.

=========================================================================
Copy the source state to the destination state.
To simplify the source, this is not supported for 16-bit MSDOS (which
doesn't have enough memory anyway to duplicate compression states).

**Native result:** `int`.

**Call shape [`deflateCopy`](../archive.lm2#L13353):**

```lm2
archive\zlib\deflateCopy(input_dest input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1336)

Source: [deflate.c:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/deflate.c#L1331) · [zlib.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L665) · [zlib.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L684)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_1ffcad38347ab4e5"></a>
## `deflateEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateEnd ( z_streamp strm )
```

deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. It may introduce some output latency (reading input without producing any output) except when forced to flush.

The detailed semantics are as follows.  deflate performs one or both of the
following actions:

- Compress more input starting at next_in and update next_in and avail_in
accordingly.  If not all input can be processed (because there is not
enough room in the output buffer), next_in and avail_in are updated and
processing will resume at this point for the next call of deflate().

- Generate more output starting at next_out and update next_out and avail_out
accordingly.  This action is forced if the parameter flush is non zero.
Forcing flush frequently degrades the compression ratio, so this parameter
should be set only when necessary.  Some output may be provided even if
flush is zero.

Before the call of deflate(), the application should ensure that at least
one of the actions is possible, by providing more input and/or consuming more
output, and updating avail_in or avail_out accordingly; avail_out should
never be zero before the call.  The application can consume the compressed
output when it wants, for example when the output buffer is full (avail_out
== 0), or after each call of deflate().  If deflate returns Z_OK and with
zero avail_out, it must be called again after making room in the output
buffer because there might be more output pending. See deflatePending(),
which can be used if desired to determine whether or not there is more output
in that case.

Normally the parameter flush is set to Z_NO_FLUSH, which allows deflate to
decide how much data to accumulate before producing output, in order to
maximize compression.

If the parameter flush is set to Z_SYNC_FLUSH, all pending output is
flushed to the output buffer and the output is aligned on a byte boundary, so
that the decompressor can get all input data available so far.  (In
particular avail_in is zero after the call if enough output space has been
provided before the call.) Flushing may degrade compression for some
compression algorithms and so it should be used only when necessary.  This
completes the current deflate block and follows it with an empty stored block
that is three bits plus filler bits to the next byte, followed by four bytes
(00 00 ff ff).

If flush is set to Z_PARTIAL_FLUSH, all pending output is flushed to the
output buffer, but the output is not aligned to a byte boundary.  All of the
input data so far will be available to the decompressor, as for Z_SYNC_FLUSH.
This completes the current deflate block and follows it with an empty fixed
codes block that is 10 bits long.  This assures that enough bytes are output
in order for the decompressor to finish the block before the empty fixed
codes block.

If flush is set to Z_BLOCK, a deflate block is completed and emitted, as
for Z_SYNC_FLUSH, but the output is not aligned on a byte boundary, and up to
seven bits of the current block are held to be written as the next byte after
the next deflate block is completed.  In this case, the decompressor may not
be provided enough bits at this point in order to complete decompression of
the data provided so far to the compressor.  It may need to wait for the next
block to be emitted.  This is for advanced applications that need to control
the emission of deflate blocks.

If flush is set to Z_FULL_FLUSH, all output is flushed as with
Z_SYNC_FLUSH, and the compression state is reset so that decompression can
restart from this point if previous compressed data has been damaged or if
random access is desired.  Using Z_FULL_FLUSH too often can seriously degrade
compression.

If deflate returns with avail_out == 0, this function must be called again
with the same value of the flush parameter and more output space (updated
avail_out), until the flush is complete (deflate returns with non-zero
avail_out).  In the case of a Z_FULL_FLUSH or Z_SYNC_FLUSH, make sure that
avail_out is greater than six when the flush marker begins, in order to avoid
repeated flush markers upon calling deflate() again when avail_out == 0.

If the parameter flush is set to Z_FINISH, pending input is processed,
pending output is flushed and deflate returns with Z_STREAM_END if there was
enough output space.  If deflate returns with Z_OK or Z_BUF_ERROR, this
function must be called again with Z_FINISH and more output space (updated
avail_out) but no more input data, until it returns with Z_STREAM_END or an
error.  After deflate has returned Z_STREAM_END, the only possible operations
on the stream are deflateReset or deflateEnd.

Z_FINISH can be used in the first deflate call after deflateInit if all the
compression is to be done in a single step.  In order to complete in one
call, avail_out must be at least the value returned by deflateBound (see
below).  Then deflate is guaranteed to return Z_STREAM_END.  If not enough
output space is provided, deflate will not return Z_STREAM_END, and it must
be called again as described above.

deflate() sets strm->adler to the Adler-32 checksum of all input read
so far (that is, total_in bytes).  If a gzip stream is being generated, then
strm->adler will be the CRC-32 checksum of the input read so far.  (See
deflateInit2 below.)

deflate() may update strm->data_type if it can make a good guess about
the input data type (Z_BINARY or Z_TEXT).  If in doubt, the data is
considered binary.  This field is only for information purposes and does not
affect the compression algorithm in any manner.

deflate() returns Z_OK if some progress has been made (more input
processed or more output produced), Z_STREAM_END if all input has been
consumed and all output has been produced (only when flush is set to
Z_FINISH), Z_STREAM_ERROR if the stream state was inconsistent (for example
if next_in or next_out was Z_NULL or the state was inadvertently written over
by the application), or Z_BUF_ERROR if no progress is possible (for example
avail_in or avail_out was zero).  Note that Z_BUF_ERROR is not fatal, and
deflate() can be called again with more input and more output space to
continue compressing.

**Native result:** `int`.

**Call shape [`deflateEnd`](../archive.lm2#L13373):**

```lm2
archive\zlib\deflateEnd(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1312)

Source: [zlib.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L255) · [zlib.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L367)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_d8ae9843d9ba0e0a"></a>
## `deflateGetDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `dictionary` | `@Bytef` | Destination for the current sliding-window dictionary bytes. † |
| `dictLength` | `@uInt` | Receives the number of dictionary bytes currently retained. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateGetDictionary ( z_streamp strm , Bytef * dictionary , uInt * dictLength )
```

Initializes the compression dictionary from the given byte sequence without producing any compressed output. When using the zlib format, this function must be called immediately after deflateInit, deflateInit2 or deflateReset, and before any call of deflate. When doing raw deflate, this function must be called either before any call of deflate, or immediately after the completion of a deflate block, i.e. after all input has been consumed and all output has been delivered when using any of the flush options Z_BLOCK, Z_PARTIAL_FLUSH, Z_SYNC_FLUSH, or Z_FULL_FLUSH. The compressor and decompressor must use exactly the same dictionary (see inflateSetDictionary).

The dictionary should consist of strings (byte sequences) that are likely
to be encountered later in the data to be compressed, with the most commonly
used strings preferably put towards the end of the dictionary.  Using a
dictionary is most useful when the data to be compressed is short and can be
predicted with good accuracy; the data can then be compressed better than
with the default empty dictionary.

Depending on the size of the compression data structures selected by
deflateInit or deflateInit2, a part of the dictionary may in effect be
discarded, for example if the dictionary is larger than the window size
provided in deflateInit or deflateInit2.  Thus the strings most likely to be
useful should be put at the end of the dictionary, not at the front.  In
addition, the current implementation of deflate will use at most the window
size minus 262 bytes of the provided dictionary.

Upon return of this function, strm->adler is set to the Adler-32 value
of the dictionary; the decompressor may later use this value to determine
which dictionary has been used by the compressor.  (The Adler-32 value
applies to the whole dictionary even if only a subset of the dictionary is
actually used by the compressor.) If a raw deflate was requested, then the
Adler-32 value is not computed and strm->adler is not set.

deflateSetDictionary returns Z_OK if success, or Z_STREAM_ERROR if a
parameter is invalid (e.g.  dictionary being Z_NULL) or the stream state is
inconsistent (for example if deflate has already been called for this stream
or if not at a block boundary for raw deflate).  deflateSetDictionary does
not perform any compression: this will be done by deflate().

**Native result:** `int`.

**Call shape [`deflateGetDictionary`](../archive.lm2#L12998):**

```lm2
archive\zlib\deflateGetDictionary(input_strm input_dictionary input_dictLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-625)

Source: [zlib.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L621) · [zlib.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_c302209dfbb81ea5"></a>
## `deflateInit2_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `level` | `int` | Compression effort level, including Z_DEFAULT_COMPRESSION; higher levels generally spend more work finding matches. † |
| `method` | `int` | Compression method identifier; this implementation requires Z_DEFLATED. † |
| `windowBits` | `int` | Logarithmic sliding-window size plus the raw-deflate or gzip wrapper selection. † |
| `memLevel` | `int` | Internal compression-memory level controlling hash tables and pending-symbol storage. † |
| `strategy` | `int` | Z_* compression strategy selecting match-search and coding behavior for the data. † |
| `version` | `const_char_ptr` | Caller's zlib version string checked for ABI compatibility during initialization. † |
| `stream_size` | `int` | Caller's sizeof(z_stream), checked against the library's stream structure size. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateInit2_ ( z_streamp strm , int level , int method , int windowBits , int memLevel , int strategy , const char * version , int stream_size )
```

**Native result:** `int`.

**Call shape [`deflateInit2_`](../archive.lm2#L12960):**

```lm2
archive\zlib\deflateInit2_(input_strm input_level input_method input_windowBits input_memLevel input_strategy input_version input_stream_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-387)

Source: [zlib.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1917)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_db085480176c5ee7"></a>
## `deflateInit_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `level` | `int` | Compression effort level, including Z_DEFAULT_COMPRESSION; higher levels generally spend more work finding matches. † |
| `version` | `const_char_ptr` | Caller's zlib version string checked for ABI compatibility during initialization. † |
| `stream_size` | `int` | Caller's sizeof(z_stream), checked against the library's stream structure size. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateInit_ ( z_streamp strm , int level , const char * version , int stream_size )
```

deflateInit and inflateInit are macros to allow checking the zlib version and the compiler's view of z_stream:

**Native result:** `int`.

**Call shape [`deflateInit_`](../archive.lm2#L12856):**

```lm2
archive\zlib\deflateInit_(input_strm input_level input_version input_stream_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-379)

Source: [zlib.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1910) · [zlib.h:1913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1913)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_dac5e153fedd9bb1"></a>
## `deflateParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `level` | `int` | Compression effort level, including Z_DEFAULT_COMPRESSION; higher levels generally spend more work finding matches. † |
| `strategy` | `int` | Z_* compression strategy selecting match-search and coding behavior for the data. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateParams ( z_streamp strm , int level , int strategy )
```

This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state. The stream will leave the compression level and any other attributes that may have been set unchanged. total_in, total_out, adler, and msg are initialized.

deflateReset returns Z_OK if success, or Z_STREAM_ERROR if the source
stream state was inconsistent (such as zalloc or state being Z_NULL).

**Native result:** `int`.

**Call shape [`deflateParams`](../archive.lm2#L12914):**

```lm2
archive\zlib\deflateParams(input_strm input_level input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-793)

Source: [zlib.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L705) · [zlib.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L715)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_c9b9bfdb872fe6a4"></a>
## `deflatePending`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `pending` | `@uint` | Receives the number of output bytes generated but not yet delivered. † |
| `bits` | `@int` | Receives the number of pending bits not yet forming a complete output byte. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflatePending ( z_streamp strm , unsigned * pending , int * bits )
```

deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes. It must be called after deflateInit() or deflateInit2(), and after deflateSetHeader() or deflateSetDictionary(), if used. This would be used to allocate an output buffer for deflation in a single pass, and so would be called before deflate(). If that first deflate() call is provided the sourceLen input bytes, an output buffer allocated to the size returned by deflateBound(), and the flush value Z_FINISH, then deflate() is guaranteed to return Z_STREAM_END. Note that it is possible for the compressed size to be larger than the value returned by deflateBound() if flush options other than Z_FINISH or Z_NO_FLUSH are used.

deflateBound_z() is the same, but takes and returns a size_t length.  Note
that a long is 32 bits on Windows.

**Native result:** `int`.

**Call shape [`deflatePending`](../archive.lm2#L13065):**

```lm2
archive\zlib\deflatePending(input_strm input_pending input_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-736)

Source: [zlib.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L772) · [zlib.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L788)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_5b4cc48e2fc4e58c"></a>
## `deflatePrime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `bits` | `int` | Number of low bits of value to insert into the raw-deflate output. † |
| `value` | `int` | Integer whose requested low bits are inserted into the stream bit buffer. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflatePrime ( z_streamp strm , int bits , int value )
```

deflateUsed() returns in *bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary. The result is in 1..8, or 0 if there has not yet been a flush. This helps determine the location of the last bit of a deflate stream.

deflateUsed returns Z_OK if success, or Z_STREAM_ERROR if the source
stream state was inconsistent.

**Native result:** `int`.

**Call shape [`deflatePrime`](../archive.lm2#L12888):**

```lm2
archive\zlib\deflatePrime(input_strm input_bits input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-759)

Source: [zlib.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L808) · [zlib.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_0199d8daa46d846b"></a>
## `deflateReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateReset ( z_streamp strm )
```

Sets the destination stream as a complete copy of the source stream.

This function can be useful when several compression strategies will be
tried, for example when there are several ways of pre-processing the input
data with a filter.  The streams that will be discarded should then be freed
by calling deflateEnd.  Note that deflateCopy duplicates the internal
compression state which can be quite large, so this strategy is slow and can
consume lots of memory.

deflateCopy returns Z_OK if success, Z_MEM_ERROR if there was not
enough memory, Z_STREAM_ERROR if the source stream state was inconsistent
(such as zalloc being Z_NULL).  msg is left unchanged in both source and
destination.  If deflateCopy fails and dest is not Z_NULL, then dest->state
is set to Z_NULL with dest otherwise unchanged, so that deflateEnd(dest) can
be called safely, though dest is not a usable stream.

**Native result:** `int`.

**Call shape [`deflateReset`](../archive.lm2#L13379):**

```lm2
archive\zlib\deflateReset(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-718)

Source: [zlib.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L686) · [zlib.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L704)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_d4317138babdac47"></a>
## `deflateResetKeep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateResetKeep ( z_streamp )
```

**Native result:** `int`.

**Call shape [`deflateResetKeep`](../archive.lm2#L13315):**

```lm2
archive\zlib\deflateResetKeep(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-644)

Source: [zlib.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2051) · [deflate.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/deflate.c#L644)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_0c48af9d462f9377"></a>
## `deflateSetDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `dictionary` | `@const_Bytef` | Preset dictionary bytes used to initialize the compression or decompression history. † |
| `dictLength` | `uInt` | Number of preset dictionary bytes. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateSetDictionary ( z_streamp strm , const Bytef * dictionary , uInt dictLength )
```

ZEXTERN int ZEXPORT deflateInit2(z_streamp strm, int level, int method, int windowBits, int memLevel, int strategy);

This is another version of deflateInit with more compression options.  The
fields zalloc, zfree and opaque must be initialized before by the caller.

The method parameter is the compression method.  It must be Z_DEFLATED in
this version of the library.

The windowBits parameter is the base two logarithm of the window size
(the size of the history buffer).  It should be in the range 8..15 for this
version of the library.  Larger values of this parameter result in better
compression at the expense of memory usage.  The default value is 15 if
deflateInit is used instead.

For the current implementation of deflate(), a windowBits value of 8 (a
window size of 256 bytes) is not supported.  As a result, a request for 8
will result in 9 (a 512-byte window).  In that case, providing 8 to
inflateInit2() will result in an error when the zlib header with 9 is
checked against the initialization of inflate().  The remedy is to not use 8
with deflateInit2() with this initialization, or at least in that case use 9
with inflateInit2().

windowBits can also be -8..-15 for raw deflate.  In this case, -windowBits
determines the window size.  deflate() will then generate raw deflate data
with no zlib header or trailer, and will not compute a check value.

windowBits can also be greater than 15 for optional gzip encoding.  Add
16 to windowBits to write a simple gzip header and trailer around the
compressed data instead of a zlib wrapper.  The gzip header will have no
file name, no extra data, no comment, no modification time (set to zero), no
header crc, and the operating system will be set to the appropriate value,
if the operating system was determined at compile time.  If a gzip stream is
being written, strm->adler is a CRC-32 instead of an Adler-32.

For raw deflate or gzip encoding, a request for a 256-byte window is
rejected as invalid, since only the zlib header provides a means of
transmitting the window size to the decompressor.

The memLevel parameter specifies how much memory should be allocated
for the internal compression state.  memLevel=1 uses minimum memory but is
slow and reduces compression ratio; memLevel=9 uses maximum memory for
optimal speed.  The default value is 8.  See zconf.h for total memory usage
as a function of windowBits and memLevel.

The strategy parameter is used to tune the compression algorithm.  Use the
value Z_DEFAULT_STRATEGY for normal data, Z_FILTERED for data produced by a
filter (or predictor), Z_RLE to limit match distances to one (run-length
encoding), or Z_HUFFMAN_ONLY to force Huffman encoding only (no string
matching).  Filtered data consists mostly of small values with a somewhat
random distribution, as produced by the PNG filters.  In this case, the
compression algorithm is tuned to compress them better.  The effect of
Z_FILTERED is to force more Huffman coding and less string matching than the
default; it is intermediate between Z_DEFAULT_STRATEGY and Z_HUFFMAN_ONLY.
Z_RLE is almost as fast as Z_HUFFMAN_ONLY, but should give better
compression for PNG image data than Huffman only.  The degree of string
matching from most to none is: Z_DEFAULT_STRATEGY, Z_FILTERED, Z_RLE, then
Z_HUFFMAN_ONLY. The strategy parameter affects the compression ratio but
never the correctness of the compressed output, even if it is not set
optimally for the given data.  Z_FIXED uses the default string matching, but
prevents the use of dynamic Huffman codes, allowing for a simpler decoder
for special applications.

deflateInit2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_STREAM_ERROR if any parameter is invalid (such as an invalid
method), or Z_VERSION_ERROR if the zlib library version (zlib_version) is
incompatible with the version assumed by the caller (ZLIB_VERSION).  msg is
set to null if there is no error message.  deflateInit2 does not perform any
compression: this will be done by deflate().

**Native result:** `int`.

**Call shape [`deflateSetDictionary`](../archive.lm2#L13024):**

```lm2
archive\zlib\deflateSetDictionary(input_strm input_dictionary input_dictLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-558)

Source: [zlib.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L542) · [zlib.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L618)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_b5680217daa75adf"></a>
## `deflateSetHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `head` | `gz_headerp` | Gzip header metadata to emit, including optional filename, comment, and extra data. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateSetHeader ( z_streamp strm , gz_headerp head )
```

deflatePrime() inserts bits in the deflate output stream. The intent is that this function is used to start off the deflate output with the bits leftover from a previous deflate stream when appending to it. As such, this function can only be used for raw deflate, and must be used before the first deflate() call after a deflateInit2() or deflateReset(). bits must be less than or equal to 16, and that many of the least significant bits of value will be inserted in the output.

deflatePrime returns Z_OK if success, Z_BUF_ERROR if there was not enough
room in the internal buffer to insert the bits, or Z_STREAM_ERROR if the
source stream state was inconsistent.

**Native result:** `int`.

**Call shape [`deflateSetHeader`](../archive.lm2#L12743):**

```lm2
archive\zlib\deflateSetHeader(input_strm input_head)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-728)

Source: [zlib.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L821) · [zlib.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L835)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_6a181ca348b0264d"></a>
## `deflateTune`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `good_length` | `int` | Match length at which the search switches to a faster, shorter search. † |
| `max_lazy` | `int` | Match-length threshold below which another position is searched for a better match. † |
| `nice_length` | `int` | Match length sufficient to stop looking for a better match. † |
| `max_chain` | `int` | Maximum number of hash-chain candidates examined during match search. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateTune ( z_streamp strm , int good_length , int max_lazy , int nice_length , int max_chain )
```

Dynamically update the compression level and compression strategy. The interpretation of level and strategy is as in deflateInit2(). This can be used to switch between compression and straight copy of the input data, or to switch to a different kind of input data requiring a different strategy. If the compression approach (which is a function of the level) or the strategy is changed, and if there have been any deflate() calls since the state was initialized or reset, then the input available so far is compressed with the old level and strategy using deflate(strm, Z_BLOCK). There are three approaches for the compression levels 0, 1..3, and 4..9 respectively. The new level and strategy will take effect at the next call of deflate().

If a deflate(strm, Z_BLOCK) is performed by deflateParams(), and it does
not have enough output space to complete, then the parameter change will not
take effect.  In this case, deflateParams() can be called again with the
same parameters and more output space to try again.

In order to assure a change in the parameters on the first try, the
deflate stream should be flushed using deflate() with Z_BLOCK or other flush
request until strm.avail_out is not zero, before calling deflateParams().
Then no more input data should be provided before the deflateParams() call.
If this is done, the old level and strategy will be applied to the data
compressed before deflateParams(), and the new level and strategy will be
applied to the data compressed after deflateParams().

deflateParams returns Z_OK on success, Z_STREAM_ERROR if the source stream
state was inconsistent or if a parameter was invalid, or Z_BUF_ERROR if
there was not enough output space to complete the compression of the
available input data before a change in the strategy or approach.  Note that
in the case of a Z_BUF_ERROR, the parameters are not changed.  A return
value of Z_BUF_ERROR is not fatal, in which case deflateParams() can be
retried with more output space.

**Native result:** `int`.

**Call shape [`deflateTune`](../archive.lm2#L12936):**

```lm2
archive\zlib\deflateTune(input_strm input_good_length input_max_lazy input_nice_length input_max_chain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-838)

Source: [zlib.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L718) · [zlib.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L753)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_892497a51e2ef979"></a>
## `deflateUsed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `bits` | `@int` | Receives the number of used bits in the last byte at the latest byte-boundary flush; zero if no such flush occurred. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT deflateUsed ( z_streamp strm , int * bits )
```

deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output. The bytes not provided would be due to the available output space having been consumed. The number of bits of output not provided are between 0 and 7, where they await more bits to join them in order to fill out a full byte. If pending or bits are Z_NULL, then those values are not set.

deflatePending returns Z_OK if success, or Z_STREAM_ERROR if the source
stream state was inconsistent.  If an int is 16 bits and memLevel is 9, then
it is possible for the number of pending bytes to not fit in an unsigned. In
that case Z_BUF_ERROR is returned and *pending is set to the maximum value
of an unsigned.

**Native result:** `int`.

**Call shape [`deflateUsed`](../archive.lm2#L13048):**

```lm2
archive\zlib\deflateUsed(input_strm input_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [deflate.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-751)

Source: [zlib.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L791) · [zlib.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_556216ec025c953e"></a>
## `get_crc_table`

### Arguments

No arguments.

**LMX result type:** `@const_z_crc_t_FAR`.

```c
ZEXTERN const z_crc_t FAR * ZEXPORT get_crc_table ( void )
```

========================================================================= This function can be used by asm versions of crc32(), and to force the generation of the CRC tables in a threaded application.

**Native result:** `const z_crc_t FAR *`.

**Call shape [`get_crc_table`](../archive.lm2#L13116):**

```lm2
archive\zlib\get_crc_table()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [crc32.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-482)

Source: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_a1e00c410ab43255"></a>
## `gzbuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `size` | `uint` | Requested internal gzip file buffer size in bytes. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzbuffer ( gzFile file , unsigned size )
```

Associate a gzFile with the file descriptor fd. File descriptors are obtained from calls like open, dup, creat, pipe or fileno (if the file has been previously opened with fopen). The mode parameter is as in gzopen. An 'e' in mode will set fd's flag to close the file on an execve() call. An 'N' in mode will set fd's non-blocking flag.

The next call of gzclose on the returned gzFile will also close the file
descriptor fd, just like fclose(fdopen(fd, mode)) closes the file descriptor
fd.  If you want to keep fd open, use fd = dup(fd_keep); gz = gzdopen(fd,
mode);.  The duplicated descriptor should be saved to avoid a leak, since
gzdopen does not close fd if it fails.  If you are using fileno() to get the
file descriptor from a FILE *, then you will have to use dup() to avoid
double-close()ing the file descriptor.  Both gzclose() and fclose() will
close the associated file descriptor, so they need to have different file
descriptors.

gzdopen returns NULL if there was insufficient memory to allocate the
gzFile state, if an invalid mode was specified (an 'r', 'w', or 'a' was not
provided, or '+' was provided), or if fd is -1.  The file descriptor is not
used until the next gz* read, write, seek, or close operation, so gzdopen
will not detect if fd is invalid (unless fd is -1).

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzbuffer`](../archive.lm2#L12342):**

```lm2
archive\zlib\gzbuffer(input_file input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-327)

Source: [gzlib.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L326) · [zlib.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1409) · [zlib.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1433)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_1810fb9c7e729028"></a>
## `gzclearerr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

```c
ZEXTERN void ZEXPORT gzclearerr ( gzFile file )
```

Return the error message for the last error which occurred on file. If errnum is not NULL, *errnum is set to zlib error number. If an error occurred in the file system and not in the compression library, *errnum is set to Z_ERRNO and the application may consult errno to get the exact error code. The error is reported by gzerror() as soon as it is detected, which may be before all of the data read prior to the error has been returned.

The application must not modify the returned string.  Future calls to
this function may invalidate the previously returned string.  If file is
closed, then the string previously returned by gzerror will no longer be
available.

gzerror() should be used to distinguish errors from end-of-file for those
functions above that do not distinguish those cases in their return values.

-- see zlib.h --

**Native result:** `void`.

**Call shape [`gzclearerr`](../archive.lm2#L12171):**

```lm2
archive\zlib\gzclearerr(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-535)

Source: [gzlib.c:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L534) · [zlib.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1785) · [zlib.h:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1802)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_6d54667e67cd07d8"></a>
## `gzclose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzclose ( gzFile file )
```

Return true (1) if file is being copied directly while reading, or false (0) if file is a gzip stream being decompressed.

If the input file is empty, gzdirect() will return true, since the input
does not contain a gzip stream.

If gzdirect() is used immediately after gzopen() or gzdopen() it will
cause buffers to be allocated to allow reading the file to determine if it
is a gzip file. Therefore if gzbuffer() is used, it should be called before
gzdirect(). If the input is being written concurrently or the device is non-
blocking, then gzdirect() may give a different answer once four bytes of
input have been accumulated, which is what is needed to confirm or deny a
gzip header. Before this, gzdirect() will return true (1).

When writing, gzdirect() returns true (1) if transparent writing was
requested ("wT" for the gzopen() mode), or false (0) otherwise.  (Note:
gzdirect() is not needed when writing.  Transparent writing must be
explicitly requested, so the application already knows the answer.  When
linking statically, using gzdirect() will include all of the zlib code for
gzip file reading and decompression, which may not be desired.)

gzclose() is in a separate file so that it is linked in only if it is used.
That way the other gzclose functions can be used instead to avoid linking in
unneeded compression or decompression routines.

**Native result:** `int`.

**Call shape [`gzclose`](../archive.lm2#L12111):**

```lm2
archive\zlib\gzclose(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzclose.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=en#line-11)

Source: [gzclose.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzclose.c#L8) · [zlib.h:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1736) · [zlib.h:1759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1759)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_79a3d1a6a6c1cc3e"></a>
## `gzclose_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzclose_r ( gzFile file )
```

Flush all pending output for file, if necessary, close file and deallocate the (de)compression state. Note that once file is closed, you cannot call gzerror with file, since its structures have been deallocated. gzclose must not be called more than once on the same file, just as free must not be called more than once on the same allocation.

gzclose will return Z_STREAM_ERROR if file is not valid, Z_ERRNO on a
file operation error, Z_MEM_ERROR if out of memory, Z_BUF_ERROR if the
last read ended in the middle of a gzip stream, or Z_OK on success.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzclose_r`](../archive.lm2#L12119):**

```lm2
archive\zlib\gzclose_r(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-704)

Source: [gzread.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L703) · [zlib.h:1760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1760) · [zlib.h:1772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1772)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_031f6828d460df24"></a>
## `gzclose_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzclose_w ( gzFile file )
```

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzclose_w`](../archive.lm2#L12125):**

```lm2
archive\zlib\gzclose_w(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-702)

Source: [gzwrite.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L701) · [zlib.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1773)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_0a6af755a632c4c0"></a>
## `gzdirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzdirect ( gzFile file )
```

Return true (1) if the end-of-file indicator for file has been set while reading, false (0) otherwise. Note that the end-of-file indicator is set only if the read tried to go past the end of the input, but came up short. Therefore, just like feof(), gzeof() may return false even if there is no more data to read, in the event that the last read request was for the exact number of bytes remaining in the input file. This will happen if the input file size is an exact multiple of the buffer size.

If gzeof() returns true, then the read functions will return no more data,
unless the end-of-file indicator is reset by gzclearerr() and the input file
has grown since the previous end of file was detected.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzdirect`](../archive.lm2#L12134):**

```lm2
archive\zlib\gzdirect(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-684)

Source: [gzread.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L683) · [zlib.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1721) · [zlib.h:1735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1735)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_9a76d5faa4712f98"></a>
## `gzdopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Existing file descriptor to wrap as a gzip stream. † |
| `mode` | `const_char_ptr` | File open mode selecting read/write/append and optional compression level or strategy. † |

**LMX result type:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzdopen ( int fd , const char * mode )
```

ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

Open the gzip (.gz) file at path for reading and decompressing, or
compressing and writing.  The mode parameter is as in fopen ("rb" or "wb")
but can also include a compression level ("wb9") or a strategy: 'f' for
filtered data as in "wb6f", 'h' for Huffman-only compression as in "wb1h",
'R' for run-length encoding as in "wb1R", or 'F' for fixed code compression
as in "wb9F".  (See the description of deflateInit2 for more information
about the strategy parameter.)  'T' will request transparent writing or
appending with no compression and not using the gzip format. 'T' cannot be
used to force transparent reading. Transparent reading is automatically
performed if there is no gzip header at the start. Transparent reading can
be disabled with the 'G' option, which will instead return an error if there
is no gzip header. 'N' will open the file in non-blocking mode.

'a' can be used instead of 'w' to request that the gzip stream that will
be written be appended to the file.  '+' will result in an error, since
reading and writing to the same gzip file is not supported.  The addition of
'x' when writing will create the file exclusively, which fails if the file
already exists.  On systems that support it, the addition of 'e' when
reading or writing will set the flag to close the file on an execve() call.

These functions, as well as gzip, will read and decode a sequence of gzip
streams in a file.  The append function of gzopen() can be used to create
such a file.  (Also see gzflush() for another way to do this.)  When
appending, gzopen does not test whether the file begins with a gzip stream,
nor does it look for the end of the gzip streams to begin appending.  gzopen
will simply append a gzip stream to the existing file.

gzopen can be used to read a file which is not in gzip format; in this
case gzread will directly read from the file without decompression.  When
reading, this will be detected automatically by looking for the magic two-
byte gzip header.

gzopen returns NULL if the file could not be opened, if there was
insufficient memory to allocate the gzFile state, or if an invalid mode was
specified (an 'r', 'w', or 'a' was not provided, or '+' was provided).
errno can be checked to determine if the reason gzopen failed was that the
file could not be opened. Note that if 'N' is in mode for non-blocking, the
open() itself can fail in order to not block. In that case gzopen() will
return NULL and errno will be EAGAIN or EWOULDBLOCK. The call to gzopen()
can then be re-tried. If the application would like to block on opening the
file, then it can use open() without O_NONBLOCK, and then gzdopen() with the
resulting file descriptor and 'N' in the mode, which will set it to non-
blocking.

-- see zlib.h --

**Native result:** `gzFile`.

**Call shape [`gzdopen`](../archive.lm2#L12419):**

```lm2
archive\zlib\gzdopen(input_fd input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-303)

Source: [gzlib.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L302) · [zlib.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1360) · [zlib.h:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_170b26f56b8111e3"></a>
## `gzeof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzeof ( gzFile file )
```

ZEXTERN z_off_t ZEXPORT gzoffset(gzFile file);

Return the current compressed (actual) read or write offset of file.  This
offset includes the count of bytes that precede the gzip stream, for example
when appending or when using gzdopen() for reading.  When reading, the
offset does not include as yet unused buffered input.  This information can
be used for a progress indicator.  On error, gzoffset() returns -1.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzeof`](../archive.lm2#L12140):**

```lm2
archive\zlib\gzeof(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-502)

Source: [gzlib.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L501) · [zlib.h:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1710) · [zlib.h:1720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1720)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_2e5cfd16b44b5c42"></a>
## `gzerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `errnum` | `@int` | Receives the gzip stream's current zlib error code. † |

**LMX result type:** `const_char_ptr`.

```c
ZEXTERN const char * ZEXPORT gzerror ( gzFile file , int * errnum )
```

Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending. The advantage to using these instead of gzclose() is that they avoid linking in zlib compression or decompression code that is not used when only reading or only writing respectively. If gzclose() is used, then both compression and decompression code will be included the application when linking to a static zlib library.

-- see zlib.h --

**Native result:** `const char *`.

**Call shape [`gzerror`](../archive.lm2#L12326):**

```lm2
archive\zlib\gzerror(input_file input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-517)

Source: [gzlib.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L516) · [zlib.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1774) · [zlib.h:1784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1784)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_39c9b673b8c6afb6"></a>
## `gzflush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `flush` | `int` | Z_* flush or completion mode controlling how the current stream operation stops or emits pending data. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzflush ( gzFile file , int flush )
```

Push c back onto the stream for file to be read as the first character on the next read. At least one character of push-back is always allowed. gzungetc() returns the character pushed, or -1 on failure. gzungetc() will fail if c is -1, and may fail if a character has been pushed but not read yet. If gzungetc is used immediately after gzopen or gzdopen, at least the output buffer size of pushed characters is allowed. (See gzbuffer above.) The pushed character will be discarded if the stream is repositioned with gzseek() or gzrewind().

gzungetc(-1, file) will force any pending seek to execute. Then gztell()
will report the position, even if the requested seek reached end of file.
This can be used to determine the number of uncompressed bytes in a gzip
file without having to read it into a buffer.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzflush`](../archive.lm2#L12277):**

```lm2
archive\zlib\gzflush(input_file input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-638)

Source: [gzwrite.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L637) · [zlib.h:1638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1638) · [zlib.h:1654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1654)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_9098d5c5caac5b42"></a>
## `gzfread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `voidp` | Destination for decompressed bytes; gzgets adds a C-string terminator. † |
| `size` | `z_size_t` | Size in bytes of one transferred element. † |
| `nitems` | `z_size_t` | Number of elements to transfer. † |
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT gzfread ( voidp buf , z_size_t size , z_size_t nitems , gzFile file )
```

Read and decompress up to len uncompressed bytes from file into buf. If the input file is not in gzip format, gzread copies the given number of bytes into the buffer directly from the file.

After reaching the end of a gzip stream in the input, gzread will continue
to read, looking for another gzip stream.  Any number of gzip streams may be
concatenated in the input file, and will all be decompressed by gzread().
If something other than a gzip stream is encountered after a gzip stream,
that remaining trailing garbage is ignored (and no error is returned).

gzread can be used to read a gzip file that is being concurrently written.
Upon reaching the end of the input, gzread will return with the available
data.  If the error code returned by gzerror is Z_OK or Z_BUF_ERROR, then
gzclearerr can be used to clear the end of file indicator in order to permit
gzread to be tried again.  Z_OK indicates that a gzip stream was completed
on the last gzread.  Z_BUF_ERROR indicates that the input file ended in the
middle of a gzip stream.  Note that gzread does not return -1 in the event
of an incomplete gzip stream.  This error is deferred until gzclose(), which
will return Z_BUF_ERROR if the last gzread ended in the middle of a gzip
stream.  Alternatively, gzerror can be used before gzclose to detect this
case.

gzread can be used to read a gzip file on a non-blocking device. If the
input stalls and there is no uncompressed data to return, then gzread() will
return -1, and errno will be EAGAIN or EWOULDBLOCK. gzread() can then be
called again.

gzread returns the number of uncompressed bytes actually read, less than
len for end of file, or -1 for error.  If len is too large to fit in an int,
then nothing is read, -1 is returned, and the error state is set to
Z_STREAM_ERROR. If some data was read before an error, then that data is
returned until exhausted, after which the next call will signal the error.

-- see zlib.h --

**Native result:** `z_size_t`.

**Call shape [`gzfread`](../archive.lm2#L12694):**

```lm2
archive\zlib\gzfread(input_buf input_size input_nitems input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-474)

Source: [gzread.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L473) · [zlib.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1461) · [zlib.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1496)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_a868d4771011d947"></a>
## `gzfwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `voidpc` | Uncompressed source bytes to write through the gzip stream. † |
| `size` | `z_size_t` | Size in bytes of one transferred element. † |
| `nitems` | `z_size_t` | Number of elements to transfer. † |
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `z_size_t`.

```c
ZEXTERN z_size_t ZEXPORT gzfwrite ( voidpc buf , z_size_t size , z_size_t nitems , gzFile file )
```

Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0. If the write destination is non-blocking, then gzwrite() may return a number of bytes written that is not 0 and less than len.

If len does not fit in an int, then 0 is returned and nothing is written.

-- see zlib.h --

**Native result:** `z_size_t`.

**Call shape [`gzfwrite`](../archive.lm2#L12713):**

```lm2
archive\zlib\gzfwrite(input_buf input_size input_nitems input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-295)

Source: [gzwrite.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L294) · [zlib.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1527) · [zlib.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1536)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_be5fc5f0501c8383"></a>
## `gzgetc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzgetc ( gzFile file )
```

Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzgetc`](../archive.lm2#L12147):**

```lm2
archive\zlib\gzgetc(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-515)

Source: [gzread.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L509) · [zlib.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1615) · [zlib.h:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1620)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_d9c28913cbc51c6e"></a>
## `gzgetc_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzgetc_ ( gzFile file )
```

backward compatibility

**Native result:** `int`.

**Call shape [`gzgetc_`](../archive.lm2#L12153):**

```lm2
archive\zlib\gzgetc_(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-546)

Source: [zlib.h:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1971)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_286f3946baacb07a"></a>
## `gzgets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `buf` | `@char` | Destination for decompressed bytes; gzgets adds a C-string terminator. † |
| `len` | `int` | Destination buffer capacity including space for the terminating zero. † |

**LMX result type:** `@char`.

```c
ZEXTERN char * ZEXPORT gzgets ( gzFile file , char * buf , int len )
```

Compress and write the given null-terminated string s to file, excluding the terminating null character.

gzputs returns the number of characters written, or -1 in case of error.
The number of characters written may be less than the length of the string
if the write destination is non-blocking.

If the length of the string does not fit in an int, then -1 is returned
and nothing is written.

-- see zlib.h --

**Native result:** `char *`.

**Call shape [`gzgets`](../archive.lm2#L12310):**

```lm2
archive\zlib\gzgets(input_file input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-618)

Source: [gzread.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L617) · [zlib.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1583) · [zlib.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1595)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_823ffe2616e2fc21"></a>
## `gzoffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `z_off_t`.

```c
ZEXTERN z_off_t ZEXPORT gzoffset ( gzFile )
```

-- see zlib.h --

**Native result:** `z_off_t`.

**Call shape [`gzoffset`](../archive.lm2#L12094):**

```lm2
archive\zlib\gzoffset(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-494)

Source: [gzlib.c:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L493) · [zlib.h:2029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2029) · [gzlib.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_18ac386cd974b6da"></a>
## `gzoffset64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `z_off64_t`.

```c
ZEXTERN z_off64_t ZEXPORT gzoffset64 ( gzFile )
```

-- see zlib.h --

**Native result:** `z_off64_t`.

**Call shape [`gzoffset64`](../archive.lm2#L12078):**

```lm2
archive\zlib\gzoffset64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-473)

Source: [gzlib.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L472) · [zlib.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1992) · [gzlib.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_17cd3a7d21342928"></a>
## `gzopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `arg2` | `const_char_ptr` | File open mode selecting read/write/append and optional compression level or strategy. † |

**LMX result type:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzopen ( const char * , const char * )
```

-- see zlib.h --

**Native result:** `gzFile`.

**Call shape [`gzopen`](../archive.lm2#L12038):**

```lm2
archive\zlib\gzopen(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-293)

Source: [gzlib.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L292) · [zlib.h:2026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2026) · [gzlib.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L293)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_51bf3d064f33db40"></a>
## `gzopen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `arg2` | `const_char_ptr` | File open mode selecting read/write/append and optional compression level or strategy. † |

**LMX result type:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzopen64 ( const char * , const char * )
```

provide 64-bit offset functions if _LARGEFILE64_SOURCE defined, and/or change the regular functions to 64 bits if _FILE_OFFSET_BITS is 64 (if both are true, the application gets the *64 functions, and the regular functions are changed to 64 bits) -- in case these are set on systems without large file support, _LFS64_LARGEFILE must also be true, except on native Windows, where 64-bit offsets are always available

-- see zlib.h --

**Native result:** `gzFile`.

**Call shape [`gzopen64`](../archive.lm2#L12047):**

```lm2
archive\zlib\gzopen64(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-298)

Source: [gzlib.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L297) · [zlib.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1981) · [zlib.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1989) · [gzlib.c:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_08c1d54b709ca484"></a>
## `gzopen_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_wchar_t_ptr` | Wide-character filesystem path of the gzip file. † |
| `mode` | `const_char_ptr` | File open mode selecting read/write/append and optional compression level or strategy. † |

**LMX result type:** `gzFile`.

```c
ZEXTERN gzFile ZEXPORT gzopen_w ( const wchar_t * path , const char * mode )
```

-- see zlib.h --

**Native result:** `gzFile`.

**Call shape [`gzopen_w`](../archive.lm2#L12215):**

```lm2
archive\zlib\gzopen_w(input_path input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-321)

Source: [gzlib.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L319) · [zlib.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2053)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_5b87b4f410281082"></a>
## `gzprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORTVA gzprintf ( gzFile file , const char * format , ... )
```

Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types. If the library defines size_t, then z_size_t is identical to size_t. If not, then z_size_t is an unsigned integer type that can contain a pointer.

gzfwrite() returns the number of full items written of size size, or zero
if there was an error.  If the multiplication of size and nitems overflows,
i.e. the product does not fit in a z_size_t, then nothing is written, zero
is returned, and the error state is set to Z_STREAM_ERROR.

If writing a concurrently read file or a non-blocking file with size != 1,
a partial item could be written, with no way of knowing how much of it was
not written, resulting in data loss.  In that case, use size == 1 or
gzwrite() instead.

**Native result:** `int`.

**Call form `gzprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [gzwrite.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-513)

Source: [zlib.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1538) · [zlib.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_3d5b0067bcb615e0"></a>
## `gzputc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `c` | `int` | Byte value to write or push back for the next read. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzputc ( gzFile file , int c )
```

Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered. If any characters are read or if len is one, the string is terminated with a null character. If no characters are read due to an end-of-file or len is less than one, then the buffer is left untouched.

gzgets returns buf which is a null-terminated string, or it returns NULL
for end-of-file or in case of error. If some data was read before an error,
then that data is returned until exhausted, after which the next call will
return NULL to signal the error.

gzgets can be used on a file being concurrently written, and on a non-
blocking device, both as for gzread(). However lines may be broken in the
middle, leaving it up to the application to reassemble them as needed.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzputc`](../archive.lm2#L12262):**

```lm2
archive\zlib\gzputc(input_file input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-322)

Source: [gzwrite.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L321) · [zlib.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1596) · [zlib.h:1614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_35d590cff62f0579"></a>
## `gzputs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `s` | `const_char_ptr` | Zero-terminated text to write without its terminating zero. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzputs ( gzFile file , const char * s )
```

Convert, format, compress, and write the arguments (...) to file under control of the string format, as in fprintf. gzprintf returns the number of uncompressed bytes actually written, or a negative zlib error code in case of error. The number of uncompressed bytes written is limited to 8191, or one less than the buffer size given to gzbuffer(). The caller should assure that this limit is not exceeded. If it is exceeded, then gzprintf() will return an error (0) with nothing written.

In that last case, there may also be a buffer overflow with unpredictable
consequences, which is possible only if zlib was compiled with the insecure
functions sprintf() or vsprintf(), because the secure snprintf() and
vsnprintf() functions were not available. That would only be the case for
a non-ANSI C compiler. zlib may have been built without gzprintf() because
secure functions were not available and having gzprintf() be insecure was
not an option, in which case, gzprintf() returns Z_STREAM_ERROR. All of
these possibilities can be determined using zlibCompileFlags().

If a Z_BUF_ERROR is returned, then nothing was written due to a stall on
the non-blocking write destination. The operation can be retried.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzputs`](../archive.lm2#L12231):**

```lm2
archive\zlib\gzputs(input_file input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-365)

Source: [gzwrite.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L364) · [zlib.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1560) · [zlib.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1582)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_7dbf06d55aafa756"></a>
## `gzread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `buf` | `voidp` | Destination for decompressed bytes; gzgets adds a C-string terminator. † |
| `len` | `uint` | Number of uncompressed bytes requested from or supplied to the gzip stream. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzread ( gzFile file , voidp buf , unsigned len )
```

Dynamically update the compression level and strategy for file. See the description of deflateInit2 for the meaning of these parameters. Previously provided data is flushed before applying the parameter changes.

gzsetparams returns Z_OK if success, Z_STREAM_ERROR if the file was not
opened for writing, Z_ERRNO if there is an error writing the flushed data,
or Z_MEM_ERROR if there is a memory allocation error.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzread`](../archive.lm2#L12358):**

```lm2
archive\zlib\gzread(input_file input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-425)

Source: [gzread.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L424) · [zlib.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1450) · [zlib.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_39d5fe2fcc1c1a22"></a>
## `gzrewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzrewind ( gzFile file )
```

ZEXTERN z_off_t ZEXPORT gzseek(gzFile file, z_off_t offset, int whence);

Set the starting position to offset relative to whence for the next gzread
or gzwrite on file.  The offset represents a number of bytes in the
uncompressed data stream.  The whence parameter is defined as in lseek(2);
the value SEEK_END is not supported.

If the file is opened for reading, this function is emulated but can be
extremely slow.  If the file is opened for writing, only forward seeks are
supported; gzseek then compresses a sequence of zeroes up to the new
starting position. For reading or writing, any actual seeking is deferred
until the next read or write operation, or close operation when writing.

gzseek returns the resulting offset location as measured in bytes from
the beginning of the uncompressed stream, or -1 in case of error, in
particular if the file is opened for writing and the new starting position
would be before the current position, or if the resulting position would
not be representable in the offset type. If gzseek returns -1, the stream
position is unchanged.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzrewind`](../archive.lm2#L12159):**

```lm2
archive\zlib\gzrewind(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-351)

Source: [gzlib.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L350) · [zlib.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1669) · [zlib.h:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1692)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_87e00f770687a721"></a>
## `gzseek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `arg2` | `z_off_t` | Offset in the uncompressed data, interpreted relative to whence. † |
| `arg3` | `int` | Seek origin such as SEEK_SET or SEEK_CUR in uncompressed coordinates. † |

**LMX result type:** `z_off_t`.

```c
ZEXTERN z_off_t ZEXPORT gzseek ( gzFile , z_off_t , int )
```

-- see zlib.h --

**Native result:** `z_off_t`.

**Call shape [`gzseek`](../archive.lm2#L12406):**

```lm2
archive\zlib\gzseek(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-442)

Source: [gzlib.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L441) · [zlib.h:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2027) · [gzlib.c:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_0b19132193476a02"></a>
## `gzseek64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `arg2` | `z_off64_t` | Offset in the uncompressed data, interpreted relative to whence. † |
| `arg3` | `int` | Seek origin such as SEEK_SET or SEEK_CUR in uncompressed coordinates. † |

**LMX result type:** `z_off64_t`.

```c
ZEXTERN z_off64_t ZEXPORT gzseek64 ( gzFile , z_off64_t , int )
```

-- see zlib.h --

**Native result:** `z_off64_t`.

**Call shape [`gzseek64`](../archive.lm2#L12391):**

```lm2
archive\zlib\gzseek64(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-372)

Source: [gzlib.c:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L371) · [zlib.h:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1990) · [gzlib.c:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_f2ad655befc6e27c"></a>
## `gzsetparams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `level` | `int` | Compression effort level, including Z_DEFAULT_COMPRESSION; higher levels generally spend more work finding matches. † |
| `strategy` | `int` | Z_* compression strategy selecting match-search and coding behavior for the data. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzsetparams ( gzFile file , int level , int strategy )
```

Set the internal buffer size used by this library's functions for file to size. The default buffer size is 8192 bytes. This function must be called after gzopen() or gzdopen(), and before any other calls that read or write the file. The buffer memory allocation is always deferred to the first read or write. Three times that size in buffer space is allocated. A larger buffer size of, for example, 64K or 128K bytes will noticeably increase the speed of decompression (reading).

The new buffer size also affects the maximum length for gzprintf().

gzbuffer() returns 0 on success, or -1 on failure, such as being called
too late.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzsetparams`](../archive.lm2#L12295):**

```lm2
archive\zlib\gzsetparams(input_file input_level input_strategy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-665)

Source: [gzwrite.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L664) · [zlib.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1434) · [zlib.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1449)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_298564dd244a2d0a"></a>
## `gztell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `z_off_t`.

```c
ZEXTERN z_off_t ZEXPORT gztell ( gzFile )
```

-- see zlib.h --

**Native result:** `z_off_t`.

**Call shape [`gztell`](../archive.lm2#L12100):**

```lm2
archive\zlib\gztell(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-465)

Source: [gzlib.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L464) · [zlib.h:2028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2028) · [gzlib.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L465)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_d7b505a2f7facb20"></a>
## `gztell64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `z_off64_t`.

```c
ZEXTERN z_off64_t ZEXPORT gztell64 ( gzFile )
```

-- see zlib.h --

**Native result:** `z_off64_t`.

**Call shape [`gztell64`](../archive.lm2#L12084):**

```lm2
archive\zlib\gztell64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzlib.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-450)

Source: [gzlib.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L449) · [zlib.h:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1991) · [gzlib.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_4ae43767855c2781"></a>
## `gzungetc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `int` | Byte value to write or push back for the next read. † |
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzungetc ( int c , gzFile file )
```

Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error. If some data was read before an error, then that data is returned until exhausted, after which the next call will return -1 to signal the error.

This is implemented as a macro for speed. As such, it does not do all of
the checking the other functions do. I.e. it does not check to see if file
is NULL, nor whether the structure file points to has been clobbered or not.

gzgetc can be used to read a gzip file on a non-blocking device. If the
input stalls and there is no uncompressed data to return, then gzgetc() will
return -1, and errno will be EAGAIN or EWOULDBLOCK. gzread() can then be
called again.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzungetc`](../archive.lm2#L12434):**

```lm2
archive\zlib\gzungetc(input_c input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzread.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-551)

Source: [gzread.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L550) · [zlib.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1621) · [zlib.h:1637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1637)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_a065b82e35cc92ed"></a>
## `gzvprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORTVA gzvprintf ( gzFile file , const char * format , va_list va )
```

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzvprintf`](../archive.lm2#L12246):**

```lm2
archive\zlib\gzvprintf(input_file input_format input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-420)

Source: [gzwrite.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L419) · [zlib.h:2058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2058)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_941515acb3004feb"></a>
## `gzwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `gzFile` | Handle for reading or writing a gzip-compressed file. † |
| `buf` | `voidpc` | Uncompressed source bytes to write through the gzip stream. † |
| `len` | `uint` | Number of uncompressed bytes requested from or supplied to the gzip stream. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT gzwrite ( gzFile file , voidpc buf , unsigned len )
```

Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does. This duplicates the interface of stdio's fread(), with size_t request and return types. If the library defines size_t, then z_size_t is identical to size_t. If not, then z_size_t is an unsigned integer type that can contain a pointer.

gzfread() returns the number of full items read of size size, or zero if
the end of the file was reached and a full item could not be read, or if
there was an error.  gzerror() must be consulted if zero is returned in
order to determine if there was an error.  If some data was read before an
error, then that data is returned until exhausted, after which the next call
will return zero and gzerror() will report the error.  If the multiplication
of size and nitems overflows, i.e. the product does not fit in a z_size_t,
then nothing is read, zero is returned, and the error state is set to
Z_STREAM_ERROR.

In the event that the end of file is reached and only a partial item is
available at the end, i.e. the remaining uncompressed data length is not a
multiple of size, then the final partial item is nevertheless read into buf
and the end-of-file flag is set.  The length of the partial item read is not
provided, but could be inferred from the result of gztell().  This behavior
is the same as that of fread() implementations in common libraries. This
could result in data loss if used with size != 1 when reading a concurrently
written file or a non-blocking file. In that case, use size == 1 or gzread()
instead.

-- see zlib.h --

**Native result:** `int`.

**Call shape [`gzwrite`](../archive.lm2#L12376):**

```lm2
archive\zlib\gzwrite(input_file input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gzwrite.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-270)

Source: [gzwrite.c:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L269) · [zlib.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1498) · [zlib.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_a554bff72fc1c357"></a>
## `inflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `flush` | `int` | Z_* flush or completion mode controlling how the current stream operation stops or emits pending data. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflate ( z_streamp strm , int flush )
```

ZEXTERN int ZEXPORT inflateInit(z_streamp strm);

Initializes the internal stream state for decompression.  The fields
next_in, avail_in, zalloc, zfree and opaque must be initialized before by
the caller.  In the current version of inflate, the provided input is not
read or consumed.  The allocation of a sliding window will be deferred to
the first call of inflate (if the decompression does not complete on the
first call).  If zalloc and zfree are set to Z_NULL, inflateInit updates
them to use default allocation functions.  total_in, total_out, adler, and
msg are initialized.

inflateInit returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_VERSION_ERROR if the zlib library version is incompatible with the
version assumed by the caller, or Z_STREAM_ERROR if the parameters are
invalid, such as a null pointer to the structure.  msg is set to null if
there is no error message.  inflateInit does not perform any decompression.
Actual decompression will be done by inflate().  So next_in, and avail_in,
next_out, and avail_out are unused and unchanged.  The current
implementation of inflateInit() does not process any header information --
that is deferred until inflate() is called.

inflate() uses a state machine to process as much input data and generate as
much output data as possible before returning.  The state machine is
structured roughly as follows:

for (;;) switch (state) {
...
case STATEn:
if (not enough input data or output space to make progress)
return;
... make progress ...
state = STATEm;
break;
...
}

so when inflate() is called again, the same case is attempted again, and
if the appropriate resources are provided, the machine proceeds to the
next state.  The NEEDBITS() macro is usually the way the state evaluates
whether it can proceed or should return.  NEEDBITS() does the return if
the requested bits are not available.  The typical use of the BITS macros
is:

NEEDBITS(n);
... do something with BITS(n) ...
DROPBITS(n);

where NEEDBITS(n) either returns from inflate() if there isn't enough
input left to load n bits into the accumulator, or it continues.  BITS(n)
gives the low n bits in the accumulator.  When done, DROPBITS(n) drops
the low n bits off the accumulator.  INITBITS() clears the accumulator
and sets the number of available bits to zero.  BYTEBITS() discards just
enough bits to put the accumulator on a byte boundary.  After BYTEBITS()
and a NEEDBITS(8), then BITS(8) would return the next byte in the stream.

NEEDBITS(n) uses PULLBYTE() to get an available byte of input, or to return
if there is no input available.  The decoding of variable length codes uses
PULLBYTE() directly in order to pull just enough bytes to decode the next
code, and no more.

Some states loop until they get enough input, making sure that enough
state information is maintained to continue the loop where it left off
if NEEDBITS() returns in the loop.  For example, want, need, and keep
would all have to actually be part of the saved state in case NEEDBITS()

**Result:** case STATEw:
while (want < need) {
NEEDBITS(n);
keep[want++] = BITS(n);
DROPBITS(n);
}
state = STATEx;
case STATEx:

As shown above, if the next state is also the next case, then the break
is omitted.

A state may also return if there is not enough output space available to
complete that state.  Those states are copying stored data, writing a
literal byte, and copying a matching string.

When returning, a "goto inf_leave" is used to update the total counters,
update the check value, and determine whether any progress has been made
during that inflate() call in order to return the proper return code.
Progress is defined as a change in either strm->avail_in or strm->avail_out.
When there is a window, goto inf_leave will update the window with the last
output written.  If a goto inf_leave occurs in the middle of decompression
and there is no window currently, goto inf_leave will create one and copy
output to the window for the next call of inflate().

In this implementation, the flush parameter of inflate() only affects the
return code (per zlib.h).  inflate() always writes as much as possible to
strm->next_out, given the space available and the provided input--the effect
documented in zlib.h of Z_SYNC_FLUSH.  Furthermore, inflate() always defers
the allocation of and copying into a sliding window until necessary, which
provides the effect documented in zlib.h for Z_FINISH when the entire input
stream available.  So the only thing the flush parameter actually does is:
when flush is set to Z_FINISH, inflate() cannot return Z_OK.  Instead it
will return Z_BUF_ERROR if it has not reached the end of the stream.

**Call shape [`inflate`](../archive.lm2#L12825):**

```lm2
archive\zlib\inflate(input_strm input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-482)

Source: [inflate.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L400) · [zlib.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L381) · [zlib.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_57021f75b7730042"></a>
## `inflateBack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `in` | `in_func` | Callback that supplies the next block of compressed input bytes. † |
| `in_desc` | `@void_FAR` | Application context passed to the compressed-input callback. † |
| `out` | `out_func` | Callback that consumes a block of decompressed output bytes. † |
| `out_desc` | `@void_FAR` | Application context passed to the decompressed-output callback. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateBack ( z_streamp strm , in_func in , void FAR * in_desc , out_func out , void FAR * out_desc )
```

strm provides the memory allocation functions and window buffer on input, and provides information on the unused input on return. For Z_DATA_ERROR returns, strm will also provide an error message.

in() and out() are the call-back input and output functions.  When
inflateBack() needs more input, it calls in().  When inflateBack() has
filled the window with output, or when it completes with data in the
window, it calls out() to write out the data.  The application must not
change the provided input until in() is called again or inflateBack()
returns.  The application must not change the window/output buffer until
inflateBack() returns.

in() and out() are called with a descriptor parameter provided in the
inflateBack() call.  This parameter can be a structure that provides the
information required to do the read or write, as well as accumulated
information on the input and output such as totals and check values.

in() should return zero on failure.  out() should return non-zero on
failure.  If either in() or out() fails, than inflateBack() returns a
Z_BUF_ERROR.  strm->next_in can be checked for Z_NULL to see whether it
was in() or out() that caused in the error.  Otherwise,  inflateBack()
returns Z_STREAM_END on success, Z_DATA_ERROR for an deflate format
error, or Z_MEM_ERROR if it could not allocate memory for the state.
inflateBack() can also return Z_STREAM_ERROR if the input parameters
are not correct, i.e. strm is Z_NULL or the state was not initialized.

**Native result:** `int`.

**Call shape [`inflateBack`](../archive.lm2#L12773):**

```lm2
archive\zlib\inflateBack(input_strm input_in input_in_desc input_out input_out_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [infback.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-191)

Source: [infback.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L164) · [zlib.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_4a01498f10b76792"></a>
## `inflateBackEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateBackEnd ( z_streamp strm )
```

inflateBack() does a raw inflate with a single call using a call-back interface for input and output. This is potentially more efficient than inflate() for file i/o applications, in that it avoids copying between the output and the sliding window by simply making the window itself the output buffer. inflate() can be faster on modern CPUs when used with large buffers. inflateBack() trusts the application to not change the output buffer passed by the output function, at least until inflateBack() returns.

inflateBackInit() must be called first to allocate the internal state
and to initialize the state with the user-provided window buffer.
inflateBack() may then be used multiple times to inflate a complete, raw
deflate stream with each call.  inflateBackEnd() is then called to free the
allocated state.

A raw deflate stream is one with no zlib or gzip header or trailer.
This routine would normally be used in a utility that reads zip or gzip
files and writes out uncompressed files.  The utility would decode the
header and process the trailer on its own, hence this routine expects only
the raw deflate stream to decompress.  This is different from the default
behavior of inflate(), which expects a zlib header and trailer around the
deflate stream.

inflateBack() uses two subroutines supplied by the caller that are then
called by inflateBack() for input and output.  inflateBack() calls those
routines until it reads a complete deflate stream and writes out all of the
uncompressed data, or until it encounters an error.  The function's
parameters and return types are defined above in the in_func and out_func
typedefs.  inflateBack() will call in(in_desc, &buf) which should return the
number of bytes of provided input, and a pointer to that input in buf.  If
there is no input available, in() must return zero -- buf is ignored in that
case -- and inflateBack() will return a buffer error.  inflateBack() will
call out(out_desc, buf, len) to write the uncompressed data buf[0..len-1].
out() should return zero on success, or non-zero on failure.  If out()
returns non-zero, inflateBack() will return with an error.  Neither in() nor
out() are permitted to change the contents of the window provided to
inflateBackInit(), which is also the buffer that out() uses to write from.
The length written by out() will be at most the window size.  Any non-zero
amount of input may be provided by in().

For convenience, inflateBack() can be provided input on the first call by
setting strm->next_in and strm->avail_in.  If that input is exhausted, then
in() will be called.  Therefore strm->next_in must be initialized before
calling inflateBack().  If strm->next_in is Z_NULL, then in() will be called
immediately for input.  If strm->next_in is not Z_NULL, then strm->avail_in
must also be initialized, and then if strm->avail_in is not zero, input will
initially be taken from strm->next_in[0 ..  strm->avail_in - 1].

The in_desc and out_desc parameters of inflateBack() is passed as the
first parameter of in() and out() respectively when they are called.  These
descriptors can be optionally used to pass any information that the caller-
supplied in() and out() functions need to do their job.

On return, inflateBack() will set strm->next_in and strm->avail_in to
pass back any unused input that was provided by the last in() call.  The
return values of inflateBack() can be Z_STREAM_END on success, Z_BUF_ERROR
if in() or out() returned an error, Z_DATA_ERROR if there was a format error
in the deflate stream (in which case strm->msg is set to indicate the nature
of the error), or Z_STREAM_ERROR if the stream was not properly initialized.
In the case of Z_BUF_ERROR, an input or output error can be distinguished
using strm->next_in which will be Z_NULL only if in() returned an error.  If
strm->next_in is not Z_NULL, then the Z_BUF_ERROR was due to out() returning
non-zero.  (in() will always be called before out(), so strm->next_in is
assured to be defined if out() returns non-zero.)  Note that inflateBack()
cannot return Z_OK.

**Native result:** `int`.

**Call shape [`inflateBackEnd`](../archive.lm2#L13388):**

```lm2
archive\zlib\inflateBackEnd(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [infback.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-572)

Source: [zlib.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1145) · [zlib.h:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_9953739ba03a2b26"></a>
## `inflateBackInit_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `windowBits` | `int` | Base-two logarithm of the caller-supplied decompression window size. † |
| `window` | `@unsigned_char_FAR` | Caller-provided buffer of 2^windowBits bytes used as the decompression sliding window. † |
| `version` | `const_char_ptr` | Caller's zlib version string checked for ABI compatibility during initialization. † |
| `stream_size` | `int` | Caller's sizeof(z_stream), checked against the library's stream structure size. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateBackInit_ ( z_streamp strm , int windowBits , unsigned char FAR * window , const char * version , int stream_size )
```

strm provides memory allocation functions in zalloc and zfree, or Z_NULL to use the library memory allocation functions.

windowBits is in the range 8..15, and window is a user-supplied
window and output buffer that is 2**windowBits bytes.

**Native result:** `int`.

**Call shape [`inflateBackInit_`](../archive.lm2#L12980):**

```lm2
archive\zlib\inflateBackInit_(input_strm input_windowBits input_window input_version input_stream_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [infback.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-25)

Source: [infback.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L18) · [zlib.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1923)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_d23ff18223153a5e"></a>
## `inflateCodesUsed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `ulong`.

```c
ZEXTERN unsigned long ZEXPORT inflateCodesUsed ( z_streamp )
```

**Native result:** `unsigned long`.

**Call shape [`inflateCodesUsed`](../archive.lm2#L13338):**

```lm2
archive\zlib\inflateCodesUsed(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1438)

Source: [zlib.h:2049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2049) · [inflate.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1438)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_664606b37b67bffc"></a>
## `inflateCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `source` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateCopy ( z_streamp dest , z_streamp source )
```

Skips invalid compressed data until a possible full flush point (see above for the description of deflate with Z_FULL_FLUSH) can be found, or until all available input is skipped. No output is provided.

inflateSync searches for a 00 00 FF FF pattern in the compressed data.
All full flush points have this pattern, but not all occurrences of this
pattern are full flush points.

inflateSync returns Z_OK if a possible full flush point has been found,
Z_BUF_ERROR if no more input was provided, Z_DATA_ERROR if no flush point
has been found, or Z_STREAM_ERROR if the stream structure was inconsistent.
In the success case, the application may save the current value of total_in
which indicates where valid compressed data was found.  In the error case,
the application may repeatedly call inflateSync, providing more input each
time, until success or end of the input data.

**Native result:** `int`.

**Call shape [`inflateCopy`](../archive.lm2#L13361):**

```lm2
archive\zlib\inflateCopy(input_dest input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1346)

Source: [zlib.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L953) · [zlib.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L971)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_2607f21c261c4951"></a>
## `inflateEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateEnd ( z_streamp strm )
```

inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. It may introduce some output latency (reading input without producing any output) except when forced to flush.

The detailed semantics are as follows.  inflate performs one or both of the
following actions:

- Decompress more input starting at next_in and update next_in and avail_in
accordingly.  If not all input can be processed (because there is not
enough room in the output buffer), then next_in and avail_in are updated
accordingly, and processing will resume at this point for the next call of
inflate().

- Generate more output starting at next_out and update next_out and avail_out
accordingly.  inflate() provides as much output as possible, until there is
no more input data or no more space in the output buffer (see below about
the flush parameter).

Before the call of inflate(), the application should ensure that at least
one of the actions is possible, by providing more input and/or consuming more
output, and updating the next_* and avail_* values accordingly.  If the
caller of inflate() does not provide both available input and available
output space, it is possible that there will be no progress made.  The
application can consume the uncompressed output when it wants, for example
when the output buffer is full (avail_out == 0), or after each call of
inflate().  If inflate returns Z_OK and with zero avail_out, it must be
called again after making room in the output buffer because there might be
more output pending.

The flush parameter of inflate() can be Z_NO_FLUSH, Z_SYNC_FLUSH, Z_FINISH,
Z_BLOCK, or Z_TREES.  Z_SYNC_FLUSH requests that inflate() flush as much
output as possible to the output buffer.  Z_BLOCK requests that inflate()
stop if and when it gets to the next deflate block boundary.  When decoding
the zlib or gzip format, this will cause inflate() to return immediately
after the header and before the first block.  When doing a raw inflate,
inflate() will go ahead and process the first block, and will return when it
gets to the end of that block, or when it runs out of data.

The Z_BLOCK option assists in appending to or combining deflate streams.
To assist in this, on return inflate() always sets strm->data_type to the
number of unused bits in the input taken from strm->next_in, plus 64 if
inflate() is currently decoding the last block in the deflate stream, plus
128 if inflate() returned immediately after decoding an end-of-block code or
decoding the complete header up to just before the first byte of the deflate
stream.  The end-of-block will not be indicated until all of the uncompressed
data from that block has been written to strm->next_out.  The number of
unused bits may in general be greater than seven, except when bit 7 of
data_type is set, in which case the number of unused bits will be less than
eight.  data_type is set as noted here every time inflate() returns for all
flush options, and so can be used to determine the amount of currently
consumed input in bits.

The Z_TREES option behaves as Z_BLOCK does, but it also returns when the
end of each deflate block header is reached, before any actual data in that
block is decoded.  This allows the caller to determine the length of the
deflate block header for later use in random access within a deflate block.
256 is added to the value of strm->data_type when inflate() returns
immediately after reaching the end of the deflate block header.

inflate() should normally be called until it returns Z_STREAM_END or an
error.  However if all decompression is to be performed in a single step (a
single call of inflate), the parameter flush should be set to Z_FINISH.  In
this case all pending input is processed and all pending output is flushed;
avail_out must be large enough to hold all of the uncompressed data for the
operation to complete.  (The size of the uncompressed data may have been
saved by the compressor for this purpose.)  The use of Z_FINISH is not
required to perform an inflation in one step.  However it may be used to
inform inflate that a faster approach can be used for the single inflate()
call.  Z_FINISH also informs inflate to not maintain a sliding window if the
stream completes, which reduces inflate's memory footprint.  If the stream
does not complete, either because not all of the stream is provided or not
enough output space is provided, then a sliding window will be allocated and
inflate() can be called again to continue the operation as if Z_NO_FLUSH had
been used.

In this implementation, inflate() always flushes as much output as
possible to the output buffer, and always uses the faster approach on the
first call.  So the effects of the flush parameter in this implementation are
on the return value of inflate() as noted below, when inflate() returns early
when Z_BLOCK or Z_TREES is used, and when inflate() avoids the allocation of
memory for a sliding window when Z_FINISH is used.

If a preset dictionary is needed after this call (see inflateSetDictionary
below), inflate sets strm->adler to the Adler-32 checksum of the dictionary
chosen by the compressor and returns Z_NEED_DICT; otherwise it sets
strm->adler to the Adler-32 checksum of all output produced so far (that is,
total_out bytes) and returns Z_OK, Z_STREAM_END or an error code as described
below.  At the end of the stream, inflate() checks that its computed Adler-32
checksum is equal to that saved by the compressor and returns Z_STREAM_END
only if the checksum is correct.

inflate() can decompress and check either zlib-wrapped or gzip-wrapped
deflate data.  The header type is detected automatically, if requested when
initializing with inflateInit2().  Any information contained in the gzip
header is not retained unless inflateGetHeader() is used.  When processing
gzip-wrapped deflate data, strm->adler32 is set to the CRC-32 of the output
produced so far.  The CRC-32 is checked against the gzip trailer, as is the
uncompressed length, modulo 2^32.

inflate() returns Z_OK if some progress has been made (more input processed
or more output produced), Z_STREAM_END if the end of the compressed data has
been reached and all uncompressed output has been produced, Z_NEED_DICT if a
preset dictionary is needed at this point, Z_DATA_ERROR if the input data was
corrupted (input stream not conforming to the zlib format or incorrect check
value, in which case strm->msg points to a string with a more specific
error), Z_STREAM_ERROR if the stream structure was inconsistent (for example
next_in or next_out was Z_NULL, or the state was inadvertently written over
by the application), Z_MEM_ERROR if there was not enough memory, Z_BUF_ERROR
if no progress was possible or if there was not enough room in the output
buffer when Z_FINISH is used.  Note that Z_BUF_ERROR is not fatal, and
inflate() can be called again with more input and more output space to
continue decompressing.  If Z_DATA_ERROR is returned, the application may
then call inflateSync() to look for a good compression block if a partial
recovery of the data is to be attempted.

**Native result:** `int`.

**Call shape [`inflateEnd`](../archive.lm2#L13396):**

```lm2
archive\zlib\inflateEnd(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1164)

Source: [zlib.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L406) · [zlib.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L525)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_0d3f0be93261f3f3"></a>
## `inflateGetDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `dictionary` | `@Bytef` | Destination for the current sliding-window dictionary bytes. † |
| `dictLength` | `@uInt` | Receives the number of dictionary bytes currently retained. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateGetDictionary ( z_streamp strm , Bytef * dictionary , uInt * dictLength )
```

Initializes the decompression dictionary from the given uncompressed byte sequence. This function must be called immediately after a call of inflate, if that call returned Z_NEED_DICT. The dictionary chosen by the compressor can be determined from the Adler-32 value returned by that call of inflate. The compressor and decompressor must use exactly the same dictionary (see deflateSetDictionary). For raw inflate, this function can be called at any time to set the dictionary. If the provided dictionary is smaller than the window and there is already data in the window, then the provided dictionary will amend what's there. The application must insure that the dictionary that was used for compression is provided.

inflateSetDictionary returns Z_OK if success, Z_STREAM_ERROR if a
parameter is invalid (e.g.  dictionary being Z_NULL) or the stream state is
inconsistent, Z_DATA_ERROR if the given dictionary doesn't match the
expected one (incorrect Adler-32 value).  inflateSetDictionary does not
perform any decompression: this will be done by subsequent calls of
inflate().

**Native result:** `int`.

**Call shape [`inflateGetDictionary`](../archive.lm2#L13008):**

```lm2
archive\zlib\inflateGetDictionary(input_strm input_dictionary input_dictLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1176)

Source: [zlib.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L917) · [zlib.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L937)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_05da648a2748092c"></a>
## `inflateGetHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `head` | `gz_headerp` | Gzip header record to populate; its optional buffers receive extra data, filename, and comment. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateGetHeader ( z_streamp strm , gz_headerp head )
```

This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits. If the upper value is -1 and the lower value is zero, then inflate() is currently decoding information outside of a block. If the upper value is -1 and the lower value is non-zero, then inflate is in the middle of a stored block, with the lower value equaling the number of bytes from the input remaining to copy. If the upper value is not -1, then it is the number of bits back from the current bit position in the input of the code (literal or length/distance pair) currently being processed. In that case the lower value is the number of bytes already emitted for that code.

A code is being processed if inflate is waiting for more input to complete
decoding of the code, or if it has completed decoding but is waiting for
more output space to write the literal or match data.

inflateMark() is used to mark locations in the input data for random
access, which may be at bit positions, and to note those cases where the
output of a code may span boundaries of random access blocks.  The current
location in the input stream can be determined from avail_in and data_type
as noted in the description for the Z_BLOCK flush parameter for inflate.

inflateMark returns the value noted above, or -65536 if the provided
source stream state was inconsistent.

**Native result:** `int`.

**Call shape [`inflateGetHeader`](../archive.lm2#L12753):**

```lm2
archive\zlib\inflateGetHeader(input_strm input_head)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1229)

Source: [zlib.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1046) · [zlib.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1073)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_16a6e3d99ab36f24"></a>
## `inflateInit2_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `windowBits` | `int` | Window-size bound and zlib/gzip/raw wrapper acceptance mode for decompression. † |
| `version` | `const_char_ptr` | Caller's zlib version string checked for ABI compatibility during initialization. † |
| `stream_size` | `int` | Caller's sizeof(z_stream), checked against the library's stream structure size. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateInit2_ ( z_streamp strm , int windowBits , const char * version , int stream_size )
```

**Native result:** `int`.

**Call shape [`inflateInit2_`](../archive.lm2#L12871):**

```lm2
archive\zlib\inflateInit2_(input_strm input_windowBits input_version input_stream_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-181)

Source: [zlib.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1921)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_621ee93a0b2addcd"></a>
## `inflateInit_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `version` | `const_char_ptr` | Caller's zlib version string checked for ABI compatibility during initialization. † |
| `stream_size` | `int` | Caller's sizeof(z_stream), checked against the library's stream structure size. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateInit_ ( z_streamp strm , const char * version , int stream_size )
```

**Native result:** `int`.

**Call shape [`inflateInit_`](../archive.lm2#L12727):**

```lm2
archive\zlib\inflateInit_(input_strm input_version input_stream_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-222)

Source: [zlib.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1915)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_b68b4064ff145a96"></a>
## `inflateMark`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `long`.

```c
ZEXTERN long ZEXPORT inflateMark ( z_streamp strm )
```

This function inserts bits in the inflate input stream. The intent is to use inflatePrime() to start inflating at a bit position in the middle of a byte. The provided bits will be used before any bytes are used from next_in. This function should be used with raw inflate, before the first inflate() call, after inflateInit2() or inflateReset(). It can also be used after an inflate() return indicates the end of a deflate block or header when using Z_BLOCK. bits must be less than or equal to 16, and that many of the least significant bits of value will be inserted in the input. The other bits in value can be non-zero, and will be ignored.

If bits is negative, then the input stream bit buffer is emptied.  Then
inflatePrime() can be called again to put bits in the buffer.  This is used
to clear out bits leftover after feeding inflate a block description prior
to feeding inflate codes.

inflatePrime returns Z_OK if success, or Z_STREAM_ERROR if the source
stream state was inconsistent, or if bits is out of range.  If inflate was
in the middle of processing a header, trailer, or stored block lengths, then
it is possible for there to be only eight bits available in the bit buffer.
In that case, bits > 8 is considered out of range.  However, when used as
outlined above, there will always be 16 bits available in the buffer for
insertion.  As noted in its documentation above, inflate records the number
of bits in the bit buffer on return in data_type. 32 minus that is the
number of bits available for insertion.  inflatePrime does not update
data_type with the new number of bits in buffer.

**Native result:** `long`.

**Call shape [`inflateMark`](../archive.lm2#L13424):**

```lm2
archive\zlib\inflateMark(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1427)

Source: [zlib.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1017) · [zlib.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1045)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_cf96981af11e46b2"></a>
## `inflatePrime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `bits` | `int` | Number of low bits of value to prepend to compressed input; a negative value clears the bit buffer. † |
| `value` | `int` | Integer whose requested low bits are inserted into the stream bit buffer. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflatePrime ( z_streamp strm , int bits , int value )
```

This function is the same as inflateReset, but it also permits changing the wrap and window size requests. The windowBits parameter is interpreted the same as it is for inflateInit2. If the window size is changed, then the memory allocated for the window is freed, and the window will be reallocated by inflate() if needed.

inflateReset2 returns Z_OK if success, or Z_STREAM_ERROR if the source
stream state was inconsistent (such as zalloc or state being Z_NULL), or if
the windowBits parameter is invalid.

**Native result:** `int`.

**Call shape [`inflatePrime`](../archive.lm2#L12898):**

```lm2
archive\zlib\inflatePrime(input_strm input_bits input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-227)

Source: [zlib.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1002) · [zlib.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1014)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_b378aa4274160a42"></a>
## `inflateReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateReset ( z_streamp strm )
```

Sets the destination stream as a complete copy of the source stream.

This function can be useful when randomly accessing a large stream.  The
first pass through the stream can periodically record the inflate state,
allowing restarting inflate at those points when randomly accessing the
stream.

inflateCopy returns Z_OK if success, Z_MEM_ERROR if there was not
enough memory, Z_STREAM_ERROR if the source stream state was inconsistent
(such as zalloc being Z_NULL).  msg is left unchanged in both source and
destination.  If inflateCopy fails and dest is not Z_NULL, then dest->state
is set to Z_NULL with dest otherwise unchanged, so that inflateEnd(dest) can
be called safely, though dest is not a usable stream.

**Native result:** `int`.

**Call shape [`inflateReset`](../archive.lm2#L13402):**

```lm2
archive\zlib\inflateReset(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-125)

Source: [zlib.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L973) · [zlib.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L989)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_b46cc13a6d16ac72"></a>
## `inflateReset2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `windowBits` | `int` | Window-size bound and zlib/gzip/raw wrapper acceptance mode for decompression. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateReset2 ( z_streamp strm , int windowBits )
```

This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state. The stream will keep attributes that may have been set by inflateInit2. total_in, total_out, adler, and msg are initialized.

inflateReset returns Z_OK if success, or Z_STREAM_ERROR if the source
stream state was inconsistent (such as zalloc or state being Z_NULL).

**Native result:** `int`.

**Call shape [`inflateReset2`](../archive.lm2#L12839):**

```lm2
archive\zlib\inflateReset2(input_strm input_windowBits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-144)

Source: [zlib.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L990) · [zlib.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1000)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_8e2859bd4f74975b"></a>
## `inflateResetKeep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateResetKeep ( z_streamp )
```

**Native result:** `int`.

**Call shape [`inflateResetKeep`](../archive.lm2#L13320):**

```lm2
archive\zlib\inflateResetKeep(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-100)

Source: [zlib.h:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2050) · [inflate.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_145ab89df2254791"></a>
## `inflateSetDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `dictionary` | `@const_Bytef` | Preset dictionary bytes used to initialize the compression or decompression history. † |
| `dictLength` | `uInt` | Number of preset dictionary bytes. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateSetDictionary ( z_streamp strm , const Bytef * dictionary , uInt dictLength )
```

ZEXTERN int ZEXPORT inflateInit2(z_streamp strm, int windowBits);

This is another version of inflateInit with an extra parameter.  The
fields next_in, avail_in, zalloc, zfree and opaque must be initialized
before by the caller.

The windowBits parameter is the base two logarithm of the maximum window
size (the size of the history buffer).  It should be in the range 8..15 for
this version of the library.  The default value is 15 if inflateInit is used
instead.  windowBits must be greater than or equal to the windowBits value
provided to deflateInit2() while compressing, or it must be equal to 15 if
deflateInit2() was not used.  If a compressed stream with a larger window
size is given as input, inflate() may return with a Z_DATA_ERROR.

windowBits can also be zero to request that inflate use the window size in
the zlib header of the compressed stream.

windowBits can also be -8..-15 for raw inflate.  In this case, -windowBits
determines the window size.  inflate() will then process raw deflate data,
not looking for a zlib or gzip header, not generating a check value, and not
looking for any check values for comparison at the end of the stream.  This
is for use with other formats that use the deflate compressed data format
such as zip.  Those formats provide their own check values.  If a custom
format is developed using the raw deflate format for compressed data, it is
recommended that a check value such as an Adler-32 or a CRC-32 be applied to
the uncompressed data as is done in the zlib, gzip, and zip formats.  For
most applications, the zlib format should be used as is.  Note that comments
above on the use in deflateInit2() applies to the magnitude of windowBits.

windowBits can also be greater than 15 for optional gzip decoding.  Add
32 to windowBits to enable zlib and gzip decoding with automatic header
detection, or add 16 to decode only the gzip format (the zlib format will
return a Z_DATA_ERROR).  If a gzip stream is being decoded, strm->adler is a
CRC-32 instead of an Adler-32.  Unlike the gunzip utility and gzread() (see
below), inflate() will *not* automatically decode concatenated gzip members.
inflate() will return Z_STREAM_END at the end of the gzip member.  The state
would need to be reset to continue decoding a subsequent gzip member.  This
must* be done if there is more data after a gzip member, in order for the
decompression to be compliant with the gzip standard (RFC 1952).

inflateInit2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_VERSION_ERROR if the zlib library version is incompatible with the
version assumed by the caller, or Z_STREAM_ERROR if the parameters are
invalid, such as a null pointer to the structure.  msg is set to null if
there is no error message.  inflateInit2 does not perform any decompression
apart from possibly reading the zlib header if present: actual decompression
will be done by inflate().  (So next_in and avail_in may be modified, but
next_out and avail_out are unused and unchanged.) The current implementation
of inflateInit2() does not process any header information -- that is
deferred until inflate() is called.

**Native result:** `int`.

**Call shape [`inflateSetDictionary`](../archive.lm2#L13032):**

```lm2
archive\zlib\inflateSetDictionary(input_strm input_dictionary input_dictLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1196)

Source: [zlib.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L860) · [zlib.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_ee375976dbb4d324"></a>
## `inflateSync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateSync ( z_streamp strm )
```

Returns the sliding dictionary being maintained by inflate. dictLength is set to the number of bytes in the dictionary, and that many bytes are copied to dictionary. dictionary must have enough space, where 32768 bytes is always enough. If inflateGetDictionary() is called with dictionary equal to Z_NULL, then only the dictionary length is returned, and nothing is copied. Similarly, if dictLength is Z_NULL, then it is not set.

inflateGetDictionary returns Z_OK on success, or Z_STREAM_ERROR if the
stream state is inconsistent.

**Native result:** `int`.

**Call shape [`inflateSync`](../archive.lm2#L13411):**

```lm2
archive\zlib\inflateSync(input_strm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1274)

Source: [zlib.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L940) · [zlib.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L952)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_3278cf11cf1a5cda"></a>
## `inflateSyncPoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateSyncPoint ( z_streamp )
```

Returns true if inflate is currently at the end of a block generated by Z_SYNC_FLUSH or Z_FULL_FLUSH. This function is used by one PPP implementation to provide an additional safety check. PPP uses Z_SYNC_FLUSH but removes the length bytes of the resulting empty stored block. When decompressing, PPP checks that at the end of input packet, inflate is waiting for these length bytes.

**Native result:** `int`.

**Call shape [`inflateSyncPoint`](../archive.lm2#L13329):**

```lm2
archive\zlib\inflateSyncPoint(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1338)

Source: [inflate.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1330) · [zlib.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2045) · [inflate.c:1338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_9bb0967a4b8064e8"></a>
## `inflateUndermine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `arg2` | `int` | Requests acceptance of invalid too-far match distances; effective only in a build enabling INFLATE_ALLOW_INVALID_DISTANCE_TOOFAR_ARRR. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateUndermine ( z_streamp , int )
```

**Native result:** `int`.

**Call shape [`inflateUndermine`](../archive.lm2#L12785):**

```lm2
archive\zlib\inflateUndermine(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1396)

Source: [zlib.h:2047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2047) · [inflate.c:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1396)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_473ff69ba9e1e63f"></a>
## `inflateValidate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `z_streamp` | zlib compression or decompression stream and its current I/O state. † |
| `arg2` | `int` | Enable or disable wrapper checksum validation during decompression. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT inflateValidate ( z_streamp , int )
```

**Native result:** `int`.

**Call shape [`inflateValidate`](../archive.lm2#L12791):**

```lm2
archive\zlib\inflateValidate(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inflate.c:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1411)

Source: [zlib.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2048) · [inflate.c:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1411)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_1b2367fd3fbb099e"></a>
## `uncompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@uLongf` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `uLong` | Length or extent of the data referenced by `source`. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT uncompress ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong sourceLen )
```

compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes. It would be used before a compress() or compress2() call to allocate the destination buffer.

**Native result:** `int`.

**Call shape [`uncompress`](../archive.lm2#L12483):**

```lm2
archive\zlib\uncompress(input_dest input_destLen input_source input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uncompr.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-97)

Source: [zlib.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1313) · [zlib.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1319)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_fd975ff62d3200b7"></a>
## `uncompress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@uLongf` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `@uLong` | Length or extent of the data referenced by `source`. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT uncompress2 ( Bytef * dest , uLongf * destLen , const Bytef * source , uLong * sourceLen )
```

Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer. On entry, *destLen is the total size of the destination buffer, which must be large enough to hold the entire uncompressed data. (The size of the uncompressed data must have been saved previously by the compressor and transmitted to the decompressor by some mechanism outside the scope of this compression library.) On exit, *destLen is the actual size of the uncompressed data.

uncompress returns Z_OK if success, Z_MEM_ERROR if there was not
enough memory, Z_BUF_ERROR if there was not enough room in the output
buffer, or Z_DATA_ERROR if the input data was corrupted or incomplete.  In
the case where there is not enough room, uncompress() will fill the output
buffer with the uncompressed data up to that point.

**Native result:** `int`.

**Call shape [`uncompress2`](../archive.lm2#L12453):**

```lm2
archive\zlib\uncompress2(input_dest input_destLen input_source input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uncompr.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-83)

Source: [zlib.h:1323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1323) · [zlib.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1339)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_20877c6265cc66a2"></a>
## `uncompress2_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@z_size_t` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `@z_size_t` | Length or extent of the data referenced by `source`. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT uncompress2_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t * sourceLen )
```

=========================================================================== Decompresses the source buffer into the destination buffer. *sourceLen is the byte length of the source buffer. Upon entry, *destLen is the total size of the destination buffer, which must be large enough to hold the entire uncompressed data. (The size of the uncompressed data must have been saved previously by the compressor and transmitted to the decompressor by some mechanism outside the scope of this compression library.) Upon exit, destLen is the size of the decompressed data and *sourceLen is the number of source bytes consumed. Upon return, source + *sourceLen points to the first unused input byte.

uncompress returns Z_OK if success, Z_MEM_ERROR if there was not enough
memory, Z_BUF_ERROR if there was not enough room in the output buffer, or
Z_DATA_ERROR if the input data was corrupted, including if the input data is
an incomplete zlib stream.

The _z versions of the functions take size_t length arguments.

**Native result:** `int`.

**Call shape [`uncompress2_z`](../archive.lm2#L12525):**

```lm2
archive\zlib\uncompress2_z(input_dest input_destLen input_source input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uncompr.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-29)

Source: [uncompr.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/uncompr.c#L11) · [zlib.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1341)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_dbaa616433522d1d"></a>
## `uncompress_z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@Bytef` | Destination storage for the operation result. † |
| `destLen` | `@z_size_t` | Length or extent of the data referenced by `dest`. † |
| `source` | `@const_Bytef` | Source data used by the operation. † |
| `sourceLen` | `z_size_t` | Length or extent of the data referenced by `source`. † |

**LMX result type:** `int`.

```c
ZEXTERN int ZEXPORT uncompress_z ( Bytef * dest , z_size_t * destLen , const Bytef * source , z_size_t sourceLen )
```

**Native result:** `int`.

**Call shape [`uncompress_z`](../archive.lm2#L12549):**

```lm2
archive\zlib\uncompress_z(input_dest input_destLen input_source input_sourceLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uncompr.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-92)

Source: [zlib.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1321)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_8b91dc377e55149b"></a>
## `zError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Zlib error code to translate to a diagnostic string. † |

**LMX result type:** `const_char_ptr`.

```c
ZEXTERN const char * ZEXPORT zError ( int )
```

undocumented functions (not part of the zlib API)

exported to allow conversion of error code to string for compress() and
uncompress()

**Native result:** `const char *`.

**Call shape [`zError`](../archive.lm2#L12202):**

```lm2
archive\zlib\zError(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zutil.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-139)

Source: [zutil.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L136) · [zlib.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2043) · [zlib.h:2044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2044) · [zutil.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L139)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_348355c35ddef6e6"></a>
## `zlibCompileFlags`

### Arguments

No arguments.

**LMX result type:** `uLong`.

```c
ZEXTERN uLong ZEXPORT zlibCompileFlags ( void )
```

All memory allocated by inflateBackInit() is freed.

inflateBackEnd() returns Z_OK on success, or Z_STREAM_ERROR if the stream
state was inconsistent.

**Native result:** `uLong`.

**Call shape [`zlibCompileFlags`](../archive.lm2#L13125):**

```lm2
archive\zlib\zlibCompileFlags()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zutil.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-31)

Source: [zlib.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1213) · [zlib.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1220)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)


<a id="method-capi_c55900f765c0a145"></a>
## `zlibVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
ZEXTERN const char * ZEXPORT zlibVersion ( void )
```

basic functions

**Native result:** `const char *`.

**Call shape [`zlibVersion`](../archive.lm2#L13106):**

```lm2
archive\zlib\zlibVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zutil.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-27)

Source: [zlib.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L222) · [zlib.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)
