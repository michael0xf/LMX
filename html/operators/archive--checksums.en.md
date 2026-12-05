# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L269) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3441) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13469) | DEFLATE/zlib compression with checksums and streaming state. |
| xxHash | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1123) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L9339) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-checksums"></a>
## Checksums

A one-shot function checks a whole buffer. Incremental variants update state over successive chunks; initialization and finalization depend on the algorithm. CRC, Adler, xxHash and SHA use distinct states and results.

### CRC and combining checksums

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `crc`, `crc1`, `crc2`, `op` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L19029)
- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L19044)
- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L19045)
- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L19046)
- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L19047)
- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L19048)
- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L19417)
- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L19418)
- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L19419)
- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L19420)
- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L19421) — Give the same result as crc32_combine(), using op in place of len2. op is is generated from len2 by crc32_combine_gen().
- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L19422) — Same as crc32(), but with a size_t length.
- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L19535)
- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L19416)
- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L19653) — mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.
- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L19844)
- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L19884)
- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L15280) — Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32.

<a id="example-capi_bbee104113a18a45"></a>
#### Example: `archive\CrcCalc`

Compute the standard CRC-32 checksum of the nine ASCII bytes 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\lzma_sdk\prepared\CrcCalc(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L78)

<a id="example-capi_21c948acc80dbbdd"></a>
#### Example: `archive\mz_crc32`

Calculate the finalized CRC-32 of ASCII 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\miniz\prepared\mz_crc32(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L70)

### Adler-32

| Arguments | Meaning and use |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `adler` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L19369)
- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L19370)
- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L19371) — Same as adler32(), but with a size_t length.
- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L19368)
- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L19649) — mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.
- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L19773)
- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L15270) — Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum.

### xxHash hashing

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr holds a streaming hash, and seed sets its initial value. copyState copies state; canonical conversions translate hash values to and from a portable byte representation. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L19292) — Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input".
- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L19293)
- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L19294)
- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L19295)
- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L19296)
- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L19297)
- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L19298)
- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L19299)
- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L19300)
- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L19301) — Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably.
- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L19302)
- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L19303)
- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L19304)
- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L19305)
- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L19306)
- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L19307)
- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L19308)
- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L19309)
- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L19310)

### SHA hashing

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `p`, `digest`, `algo` | SHA state, the final-digest buffer and an algorithm variant identifier where accepted by the operation. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L19033)
- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L19034)
- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L19035)
- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L19036)
- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L19264)
- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L19265)
- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L19266)
- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L19267)
- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L19268)
- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L19269)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
