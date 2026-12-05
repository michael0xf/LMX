# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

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

- `archive\CPU_IsSupported_CRC32`
- `archive\Crc64GenerateTable`
- `archive\Crc64Update`
- `archive\CrcCalc`
- `archive\CrcGenerateTable`
- `archive\CrcUpdate`
- `archive\crc32_combine`
- `archive\crc32_combine64`
- `archive\crc32_combine_gen`
- `archive\crc32_combine_gen64`
- `archive\crc32_combine_op` — Give the same result as crc32_combine(), using op in place of len2. op is is generated from len2 by crc32_combine_gen().
- `archive\crc32_z` — Same as crc32(), but with a size_t length.
- `archive\get_crc_table`
- `archive\miniz__crc32`
- `archive\mz_crc32` — mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.
- `archive\z7_GetFunc_CrcUpdate`
- `archive\zip_entry_crc32`
- `archive\zlib__crc32` — Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32.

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

- `archive\adler32_combine`
- `archive\adler32_combine64`
- `archive\adler32_z` — Same as adler32(), but with a size_t length.
- `archive\miniz__adler32`
- `archive\mz_adler32` — mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.
- `archive\tdefl_get_adler32`
- `archive\zlib__adler32` — Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum.

### xxHash hashing

- `archive\XXH32` — Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input".
- `archive\XXH32_canonicalFromHash`
- `archive\XXH32_copyState`
- `archive\XXH32_createState`
- `archive\XXH32_digest`
- `archive\XXH32_freeState`
- `archive\XXH32_hashFromCanonical`
- `archive\XXH32_reset`
- `archive\XXH32_update`
- `archive\XXH64` — Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably.
- `archive\XXH64_canonicalFromHash`
- `archive\XXH64_copyState`
- `archive\XXH64_createState`
- `archive\XXH64_digest`
- `archive\XXH64_freeState`
- `archive\XXH64_hashFromCanonical`
- `archive\XXH64_reset`
- `archive\XXH64_update`
- `archive\XXH_versionNumber`

### SHA hashing

- `archive\CPU_IsSupported_SHA`
- `archive\CPU_IsSupported_SHA1`
- `archive\CPU_IsSupported_SHA2`
- `archive\CPU_IsSupported_SHA512`
- `archive\Sha256Prepare`
- `archive\Sha256_Final`
- `archive\Sha256_Init`
- `archive\Sha256_InitState`
- `archive\Sha256_SetFunction`
- `archive\Sha256_Update`

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
