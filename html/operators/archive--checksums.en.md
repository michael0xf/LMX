# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_kuba_zip.lmx) |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_zlib.lmx) |
| xxHash | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_miniz.lmx) |

<a id="purpose-checksums"></a>
## Checksums

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L136)
- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L140)
- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L142)
- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L144)
- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L145)
- [`archive\Crc64GenerateTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L160)
- [`archive\Crc64Update`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L161)
- [`archive\CrcCalc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L162)
- [`archive\CrcGenerateTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L163)
- [`archive\CrcUpdate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L164)
- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L324)
- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L325)
- [`archive\Sha256Prepare`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L439)
- [`archive\Sha256_Final`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L440)
- [`archive\Sha256_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L441)
- [`archive\Sha256_InitState`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L442)
- [`archive\Sha256_SetFunction`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L443)
- [`archive\Sha256_Update`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L444)
- [`archive\XXH32`](../../docs/core_catalog/catalog/systems_lz4.lmx#L167) — Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input".
- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/catalog/systems_lz4.lmx#L168)
- [`archive\XXH32_copyState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L169)
- [`archive\XXH32_createState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L170)
- [`archive\XXH32_digest`](../../docs/core_catalog/catalog/systems_lz4.lmx#L171)
- [`archive\XXH32_freeState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L172)
- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/catalog/systems_lz4.lmx#L173)
- [`archive\XXH32_reset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L174)
- [`archive\XXH32_update`](../../docs/core_catalog/catalog/systems_lz4.lmx#L175)
- [`archive\XXH64`](../../docs/core_catalog/catalog/systems_lz4.lmx#L176) — Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably.
- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/catalog/systems_lz4.lmx#L177)
- [`archive\XXH64_copyState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L178)
- [`archive\XXH64_createState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L179)
- [`archive\XXH64_digest`](../../docs/core_catalog/catalog/systems_lz4.lmx#L180)
- [`archive\XXH64_freeState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L181)
- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/catalog/systems_lz4.lmx#L182)
- [`archive\XXH64_reset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L183)
- [`archive\XXH64_update`](../../docs/core_catalog/catalog/systems_lz4.lmx#L184)
- [`archive\XXH_versionNumber`](../../docs/core_catalog/catalog/systems_lz4.lmx#L187)
- [`archive\adler32_combine`](../../docs/core_catalog/catalog/base_zlib.lmx#L53)
- [`archive\adler32_combine64`](../../docs/core_catalog/catalog/base_zlib.lmx#L54)
- [`archive\adler32_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L55) — Same as adler32(), but with a size_t length.
- [`archive\crc32_combine`](../../docs/core_catalog/catalog/base_zlib.lmx#L65)
- [`archive\crc32_combine64`](../../docs/core_catalog/catalog/base_zlib.lmx#L66)
- [`archive\crc32_combine_gen`](../../docs/core_catalog/catalog/base_zlib.lmx#L68)
- [`archive\crc32_combine_gen64`](../../docs/core_catalog/catalog/base_zlib.lmx#L69)
- [`archive\crc32_combine_op`](../../docs/core_catalog/catalog/base_zlib.lmx#L70) — Give the same result as crc32_combine(), using op in place of len2. op is is generated from len2 by crc32_combine_gen().
- [`archive\crc32_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L71) — Same as crc32(), but with a size_t length.
- [`archive\get_crc_table`](../../docs/core_catalog/catalog/base_zlib.lmx#L92)
- [`archive\miniz__adler32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L65)
- [`archive\miniz__crc32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L70)
- [`archive\mz_adler32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L86) — mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.
- [`archive\mz_crc32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L91) — mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.
- [`archive\tdefl_get_adler32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L199)
- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L602)
- [`archive\zip_entry_crc32`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L52)
- [`archive\zlib__adler32`](../../docs/core_catalog/catalog/base_zlib.lmx#L51) — Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum.
- [`archive\zlib__crc32`](../../docs/core_catalog/catalog/base_zlib.lmx#L63) — Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32.

<a id="example-capi_bbee104113a18a45"></a>
### Example: `archive\CrcCalc`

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

[Example and result check](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx)

<a id="example-capi_21c948acc80dbbdd"></a>
### Example: `archive\mz_crc32`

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

[Example and result check](../../docs/core_catalog/bindings/systems_miniz.help.lmx)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
