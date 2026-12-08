# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L269) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3208) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12007) | DEFLATE/zlib compression with checksums and streaming state. |
| xxHash | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L958) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-checksums"></a>
## Checksums

A one-shot function checks a whole buffer. Incremental variants update state over successive chunks; initialization and finalization depend on the algorithm. CRC, Adler, xxHash and SHA use distinct states and results.

### CRC and combining checksums

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `crc`, `crc1`, `crc2`, `op` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6674)

  **Call shape [`CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6674):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRC32()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [CpuArch.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-787) · [CpuArch.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-825)

  Source: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95ae6796c331c2a8).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6759)

  extern UInt64 g_Crc64Table[];

  **Call shape [`Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6759):**

  ```lm2
  archive\lzma_sdk\Crc64GenerateTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bdf8aa0eb25c6746).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4941)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Call shape [`Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4941):**

  ```lm2
  archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d653177390a6a770).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4980)

  **Call shape [`CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4980):**

  ```lm2
  archive\lzma_sdk\CrcCalc(input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zCrc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-298)

  Source: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbee104113a18a45).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6800)

  Call CrcGenerateTable one time before other CRC functions

  **Call shape [`CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6800):**

  ```lm2
  archive\lzma_sdk\CrcGenerateTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [7zCrc.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-308)

  Source: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_191acfa161c0b61d).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4900)

  **Call shape [`CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4900):**

  ```lm2
  archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab260654a8551074).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12676)

  **Call shape [`crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12676):**

  ```lm2
  archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc32.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-981)

  Source: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031) · [crc32.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L981)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1ed8b56517cc7169).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12655)

  **Call shape [`crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12655):**

  ```lm2
  archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc32.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-976)

  Source: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994) · [crc32.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L976)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a41f845b98b94ab5).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13273)

  **Call shape [`crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13273):**

  ```lm2
  archive\zlib\crc32_combine_gen(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc32.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-964)

  Source: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032) · [crc32.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1edb3d5c722d3869).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13253)

  **Call shape [`crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13253):**

  ```lm2
  archive\zlib\crc32_combine_gen64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc32.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-954)

  Source: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995) · [crc32.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_593e8de0636544ff).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L13170)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Call shape [`crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L13170):**

  ```lm2
  archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc32.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-969)

  Source: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b5abdd00091862fc).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12634)

  Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32. A CRC-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the crc. Pre- and post-conditioning (one's complement) is performed within this function so it shouldn't be done by the application.

  **Call shape [`crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12634):**

  ```lm2
  archive\zlib\crc32_z(input_crc input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [crc32.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-508) · [crc32.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-626)

  Source: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b0e53a585b0dc546).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L13116)

  ========================================================================= This function can be used by asm versions of crc32(), and to force the generation of the CRC tables in a threaded application.

  **Call shape [`get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L13116):**

  ```lm2
  archive\zlib\get_crc_table()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crc32.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-482)

  Source: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_556216ec025c953e).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L8854)

  **Call shape [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L8854):**

  ```lm2
  archive\miniz\crc32(input_crc input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniz.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578)

  Source: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0506acf5bd86049).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8862)

  mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

  **Call shape [`mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8862):**

  ```lm2
  archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [miniz.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-70) · [miniz.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-95)

  Source: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21c948acc80dbbdd).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7636)

  **Call shape [`z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7636):**

  ```lm2
  archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zCrc.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-377)

  Source: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7286ebdd682fea0).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L781)

  Returns CRC-32 checksum of the current zip entry.

  **Result:** the CRC-32 checksum.

  **Upstream usage excerpt:**

  ```c
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
  unsigned int crc = zip_entry_crc32(zip);
  int isdir = zip_entry_isdir(zip);

  size_human(uncomp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  size_human(comp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  printf(" %08x", crc);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L781):**

  ```lm2
  archive\kuba_zip\zip_entry_crc32(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2393)

  Source: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f38e3feb24123668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_crc32](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L12600)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Call shape [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L12600):**

  ```lm2
  archive\zlib\crc32(input_crc input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc32.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-946)

  Source: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_339deaaf0dc42c50).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

<a id="example-capi_bbee104113a18a45"></a>
#### Call template: `archive\CrcCalc`

Compute the standard CRC-32 checksum of the nine ASCII bytes 123456789.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_void_ptr: data
        size_t: size
        return: archive\lzma_sdk\UInt32_Z7_FASTCALL
        run:
            return: archive\CrcCalc(data size)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte native buffer containing ASCII 123456789. |
| `size` | `9` — The byte count, excluding a terminating zero. |

Conditions of this example:

- Run CrcGenerateTable once before calculating a checksum; keep the input buffer alive for the call.
- Select the header profile that defines UInt32 and Z7_FASTCALL before compiling the native declaration.

The check expects the native result: `3421780262`.

[LMX example](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L54) · [LMX test](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L68)

Test execution status: `NOT_RUN`.

<a id="example-capi_21c948acc80dbbdd"></a>
#### Call template: `archive\mz_crc32`

Calculate the finalized CRC-32 of ASCII 123456789.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        archive\miniz\mz_ulong: crc
        const_uchar_ptr: ptr
        size_t: buf_len
        return: archive\miniz\mz_ulong
        run:
            return: archive\mz_crc32(crc ptr buf_len)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `crc` | `0` — Initial CRC accumulator for a new input. |
| `ptr` | A readable byte buffer containing the nine ASCII digits 123456789. |
| `buf_len` | `9` — Exact input byte length. |

Conditions of this example:

- The checksum call borrows the bytes and allocates no archive or compressor state.

The check expects the native result: `3421780262`.

[LMX example](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L72)

Test execution status: `NOT_RUN`.

### Adler-32

| Arguments | Meaning and use |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `adler` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12669)

  **Call shape [`adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12669):**

  ```lm2
  archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [adler32.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-158)

  Source: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030) · [adler32.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_dcae325360586b57).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12648)

  **Call shape [`adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12648):**

  ```lm2
  archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [adler32.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-162)

  Source: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993) · [adler32.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6f13e96144726dd7).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12617)

  Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum. An Adler-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the checksum.

  **Call shape [`adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12617):**

  ```lm2
  archive\zlib\adler32_z(input_adler input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [adler32.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-61)

  Source: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7c929f7e26849776).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L8833)

  **Call shape [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L8833):**

  ```lm2
  archive\miniz\adler32(input_adler input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniz.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583)

  Source: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59c05919ff2347f).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8841)

  mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

  **Call shape [`mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8841):**

  ```lm2
  archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-40)

  Source: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b8b4c65c54f7017d).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)

- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10368)

  **Call shape [`tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10368):**

  ```lm2
  archive\miniz\tdefl_get_adler32(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_tdef.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1381)

  Source: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f35053ed03415d0f).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_get_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L12586)

  These functions are not related to compression but are exported anyway because they might be useful in applications using the compression library.

  **Call shape [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L12586):**

  ```lm2
  archive\zlib\adler32(input_adler input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [adler32.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-128)

  Source: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8a8201965bb8d0b4).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

### xxHash hashing

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr holds a streaming hash, and seed sets its initial value. copyState copies state; canonical conversions translate hash values to and from a portable byte representation. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1649)

  Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input". The memory between input & input+length must be valid (allocated and read-accessible). "seed" can be used to alter the result predictably. Speed on Core 2 Duo @ 3 GHz (single thread, SMHasher benchmark) : 5.4 GB/s

  **Call shape [`XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1649):**

  ```lm2
  archive\lz4\XXH32(input_input input_length input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-392)

  Source: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_333a3dcb43470d1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2290)

  Default XXH result types are basic unsigned 32 and 64 bits. The canonical representation follows human-readable write convention, aka big-endian (large digits first). These functions allow transformation of hash result into and from its canonical format. This way, hash values can be written into a file or buffer, remaining comparable across different systems.

  **Call shape [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2290):**

  ```lm2
  archive\lz4\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-565)

  Source: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_74b63ddd20e0abce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_canonicalFromHash](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2315)

  **Call shape [`XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2315):**

  ```lm2
  archive\lz4\XXH32_copyState(input_dst_state input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-432)

  Source: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_839cae9e58b5db87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_copyState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2759)

  ====== Hash streaming ======

  **Call shape [`XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2759):**

  ```lm2
  archive\lz4\XXH32_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xxhash.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-422)

  Source: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2bc8cd91c141b3fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_createState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2968)

  **Call shape [`XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2968):**

  ```lm2
  archive\lz4\XXH32_digest(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-546)

  Source: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_020d9f7dd118c06e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_digest](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2905)

  **Call shape [`XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2905):**

  ```lm2
  archive\lz4\XXH32_freeState(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-426)

  Source: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_83575a233cf6f418).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_freeState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2958)

  **Call shape [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2958):**

  ```lm2
  archive\lz4\XXH32_hashFromCanonical(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-572)

  Source: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e2a6119f38bb68b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_hashFromCanonical](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2327)

  **Call shape [`XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2327):**

  ```lm2
  archive\lz4\XXH32_reset(input_statePtr input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-437)

  Source: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a0f7e7b9b288a477).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_reset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2304)

  **Call shape [`XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2304):**

  ```lm2
  archive\lz4\XXH32_update(input_statePtr input_input input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-515)

  Source: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4ad88edf4fda95e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH32_update](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1666)

  Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably. This function runs faster on 64-bit systems, but slower on 32-bit systems (see benchmark).

  **Call shape [`XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1666):**

  ```lm2
  archive\lz4\XXH64(input_input input_length input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-855)

  Source: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_13faa360c257c582).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2339)

  ====== Canonical representation ======

  **Call shape [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2339):**

  ```lm2
  archive\lz4\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1018)

  Source: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4850cb63b001141c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_canonicalFromHash](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2364)

  **Call shape [`XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2364):**

  ```lm2
  archive\lz4\XXH64_copyState(input_dst_state input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-893)

  Source: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_eb9459af6144c1f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_copyState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2768)

  ====== Hash Streaming ======

  **Call shape [`XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2768):**

  ```lm2
  archive\lz4\XXH64_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xxhash.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-883)

  Source: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a45be822702e4ae1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_createState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2988)

  **Call shape [`XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2988):**

  ```lm2
  archive\lz4\XXH64_digest(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1005)

  Source: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c568af6e247c2597).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_digest](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2915)

  **Call shape [`XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2915):**

  ```lm2
  archive\lz4\XXH64_freeState(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-887)

  Source: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e62966bfeb11cfe7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_freeState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2978)

  **Call shape [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2978):**

  ```lm2
  archive\lz4\XXH64_hashFromCanonical(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1025)

  Source: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6dc86d289022441e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_hashFromCanonical](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2376)

  **Call shape [`XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2376):**

  ```lm2
  archive\lz4\XXH64_reset(input_statePtr input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-898)

  Source: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_882563d7a1ae60e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_reset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2353)

  **Call shape [`XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2353):**

  ```lm2
  archive\lz4\XXH64_update(input_statePtr input_input input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xxhash.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-971)

  Source: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2d6bc3e529cc381f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH64_update](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2791)

  ************************************ Version *************************************

  **Call shape [`XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2791):**

  ```lm2
  archive\lz4\XXH_versionNumber()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xxhash.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-257)

  Source: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06f3187ba047c0ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: XXH_versionNumber](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

### SHA hashing

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `p`, `digest`, `algo` | SHA state, the final-digest buffer and an algorithm variant identifier where accepted by the operation. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6694)

  **Call shape [`CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6694):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-474)

  Source: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c05ee90bf75eca6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6700)

  BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Call shape [`CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6700):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA1()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-853)

  Source: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4a61c69e3932e676).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6705)

  **Call shape [`CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6705):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-854)

  Source: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_604b8db1da78dfef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6710)

  **Call shape [`CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6710):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA512()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [CpuArch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-488) · [CpuArch.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-835)

  Source: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d09769f6217928f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6786)

  call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

  **Call shape [`Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6786):**

  ```lm2
  archive\lzma_sdk\Sha256Prepare()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6058ff26ea4d79ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5839)

  **Call shape [`Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5839):**

  ```lm2
  archive\lzma_sdk\Sha256_Final(input_p input_digest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1bf0462f6e2bb8cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7362)

  **Call shape [`Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7362):**

  ```lm2
  archive\lzma_sdk\Sha256_Init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cac6b8088009928a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7367)

  **Call shape [`Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7367):**

  ```lm2
  archive\lzma_sdk\Sha256_InitState(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_417b3d3b006effd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5867)

  Sha256_SetFunction()

  **Result:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
  1 - func_UpdateBlocks was set according (algo) value.

  **Call shape [`Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5867):**

  ```lm2
  archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ff5051eb8ecbf20d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5852)

  **Call shape [`Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5852):**

  ```lm2
  archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1847108accd55c54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
