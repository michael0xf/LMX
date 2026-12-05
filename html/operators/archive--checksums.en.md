# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | DEFLATE/zlib compression with checksums and streaming state. |
| xxHash | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-checksums"></a>
## Checksums

A one-shot function checks a whole buffer. Incremental variants update state over successive chunks; initialization and finalization depend on the algorithm. CRC, Adler, xxHash and SHA use distinct states and results.

### CRC and combining checksums

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `crc`, `crc1`, `crc2`, `op` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3155)
- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3298)
- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3309)
- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3323)
- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2723)
- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3336)
- [`archive\crc32_combine`](../../docs/core_catalog/bindings/base_zlib.lm3#L1029)
- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/base_zlib.lm3#L1043)
- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/base_zlib.lm3#L1057)
- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/base_zlib.lm3#L1069)
- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/base_zlib.lm3#L1081) — Give the same result as crc32_combine(), using op in place of len2. op is is generated from len2 by crc32_combine_gen().
- [`archive\crc32_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L1095) — Same as crc32(), but with a size_t length.
- [`archive\get_crc_table`](../../docs/core_catalog/bindings/base_zlib.lm3#L1343)
- [`archive\miniz__crc32`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1272)
- [`archive\mz_crc32`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1527) — mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.
- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6637)
- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archives_kuba_zip.lm3#L527)
- [`archive\zlib__crc32`](../../docs/core_catalog/bindings/base_zlib.lm3#L1015) — Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32.

<a id="example-capi_bbee104113a18a45"></a>
#### Example: `archive\CrcCalc`

Compute the standard CRC-32 checksum of the nine ASCII bytes 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_lzma_sdk\capi_bbee104113a18a45(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte native buffer containing ASCII 123456789. |
| `size` | `9` — The byte count, excluding a terminating zero. |

Conditions of this example:

- Run CrcGenerateTable once before admitting checksum requests; keep the input buffer alive for the call.
- The UInt32 return is hidden by Z7_FASTCALL in the scanned declaration; admit its exact unsigned 32-bit ABI before decoding the result.

The example check expects: `3421780262`.

[LMX example](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L77)

<a id="example-capi_21c948acc80dbbdd"></a>
#### Example: `archive\mz_crc32`

Calculate the finalized CRC-32 of ASCII 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_miniz\capi_21c948acc80dbbdd(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_crc` | `0` — Initial CRC accumulator for a new input. |
| `arg_ptr` | A readable byte buffer containing the nine ASCII digits 123456789. |
| `arg_buf_len` | `9` — Exact input byte length. |

Conditions of this example:

- The checksum call borrows the bytes and allocates no archive or compressor state.

The example check expects: `3421780262`.

[LMX example](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L69)

### Adler-32

| Arguments | Meaning and use |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `adler` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/base_zlib.lm3#L887)
- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/base_zlib.lm3#L901)
- [`archive\adler32_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L915) — Same as adler32(), but with a size_t length.
- [`archive\miniz__adler32`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1215)
- [`archive\mz_adler32`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1470) — mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.
- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2917)
- [`archive\zlib__adler32`](../../docs/core_catalog/bindings/base_zlib.lm3#L873) — Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum.

### xxHash hashing

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr holds a streaming hash, and seed sets its initial value. copyState copies state; canonical conversions translate hash values to and from a portable byte representation. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2226) — Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input".
- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2240)
- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2253)
- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2266)
- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2277)
- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2289)
- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2301)
- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2313)
- [`archive\XXH32_update`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2326)
- [`archive\XXH64`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2340) — Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably.
- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2354)
- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2367)
- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2380)
- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2391)
- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2403)
- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2415)
- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2427)
- [`archive\XXH64_update`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2440)
- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1001)

### SHA hashing

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `p`, `digest`, `algo` | SHA state, the final-digest buffer and an algorithm variant identifier where accepted by the operation. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3199)
- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3210)
- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3221)
- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3232)
- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2738)
- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5430)
- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5443)
- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5455)
- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5467)
- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5480)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
