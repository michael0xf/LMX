# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L279) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3175) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_zlib.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12020) | DEFLATE/zlib compression with checksums and streaming state. |
| xxHash | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_lz4.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L968) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_miniz.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8312) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-checksums"></a>
## Checksums

A one-shot function checks a whole buffer. Incremental variants update state over successive chunks; initialization and finalization depend on the algorithm. CRC, Adler, xxHash and SHA use distinct states and results.

### CRC and combining checksums

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `crc`, `crc1`, `crc2`, `op` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6593)

  **Call shape [`CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6593):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRC32()
  ```

  **C implementation — source variants:** [CpuArch.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-787) · [CpuArch.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-825)

  Source: [CpuArch.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-695) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95ae6796c331c2a8).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6678)

  extern UInt64 g_Crc64Table[];

  **Call shape [`Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6678):**

  ```lm2
  archive\lzma_sdk\Crc64GenerateTable()
  ```

  Source: [XzCrc64.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-13) · [LMX adapter: archive.lm2:6672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6672) · [XzCrc64.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-15) · [LMX adapter: archive.lm2:6672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6672)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bdf8aa0eb25c6746).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4804)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Call shape [`Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4804):**

  ```lm2
  archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
  ```

  Source: [XzCrc64.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-19) · [LMX adapter: archive.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4794) · [XzCrc64.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=en#line-21) · [LMX adapter: archive.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4794)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d653177390a6a770).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4843)

  **Call shape [`CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4843):**

  ```lm2
  archive\lzma_sdk\CrcCalc(input_data input_size)
  ```

  **C implementation:** [7zCrc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-298)

  Source: [7zCrc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-21) · [LMX adapter: archive.lm2:4836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4836)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbee104113a18a45).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6719)

  Call CrcGenerateTable one time before other CRC functions

  **Call shape [`CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6719):**

  ```lm2
  archive\lzma_sdk\CrcGenerateTable()
  ```

  <a id="worked-capi_191acfa161c0b61d"></a>
  **LMX example · `CrcGenerateTable`**

  Count calls to `CrcGenerateTable` while processing the next item.

  ```lm2
  if: hasItem
      archive\lzma_sdk\CrcGenerateTable()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [7zCrc.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-308)

  Source: [7zCrc.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-13) · [LMX adapter: archive.lm2:6713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6713) · [7zCrc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-14) · [LMX adapter: archive.lm2:6713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6713)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_191acfa161c0b61d).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4762)

  **Call shape [`CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4762):**

  ```lm2
  archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
  ```

  Source: [7zCrc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-20) · [LMX adapter: archive.lm2:4753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4753)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab260654a8551074).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12687)

  **Call shape [`crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12687):**

  ```lm2
  archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [crc32.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-981)

  Source: [zlib.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2031) · [LMX adapter: archive.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12671) · [crc32.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-981)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1ed8b56517cc7169).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

  <a id="scenario-zlib-combine-checksums"></a>
  **Combine checksums of two blocks**

  The chunks “1234” and “56789” can be read independently. Compute each CRC-32 and combine them using the second chunk’s length.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  # Adapter: ../bindings/archive.lm2; reference: ../bindings/help/base_zlib.md.
  ZlibCombineChecksums:
      return: int
      run:
          []uchar: first := [49 50 51 52]
          []uchar: second := [53 54 55 56 57]
          []uchar: whole := [49 50 51 52 53 54 55 56 57]
          archive\zlib\uLong: left := archive\zlib\crc32(0 @first[0] 4)
          archive\zlib\uLong: right := archive\zlib\crc32(0 @second[0] 5)
          archive\zlib\uLong: combined := archive\crc32_combine(left right 5)
          if: combined != archive\zlib\crc32(0 @whole[0] 9) || combined != 0xcbf43926
              return: 1
          if: archive\crc32_combine(left right 4) = combined
              return: 1
          Standard\puts("zlib-combine-checksums: ok")
          return: 0
  ```

  The result equals the CRC-32 of “123456789”: 0xCBF43926. Combining checksums does not require reading the original data again.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-combine-checksums.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-combine-checksums.lm3&lang=en&ref=main#line-1)

- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12666)

  **Call shape [`crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12666):**

  ```lm2
  archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [crc32.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-976)

  Source: [zlib.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1994) · [LMX adapter: archive.lm2:12650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12650) · [crc32.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-976)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a41f845b98b94ab5).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13296)

  **Call shape [`crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13296):**

  ```lm2
  archive\zlib\crc32_combine_gen(input_arg1)
  ```

  **C implementation:** [crc32.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-964)

  Source: [zlib.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2032) · [LMX adapter: archive.lm2:13291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13291) · [crc32.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1edb3d5c722d3869).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13276)

  **Call shape [`crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13276):**

  ```lm2
  archive\zlib\crc32_combine_gen64(input_arg1)
  ```

  **C implementation:** [crc32.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-954)

  Source: [zlib.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1995) · [LMX adapter: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13271) · [crc32.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_593e8de0636544ff).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L13193)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Call shape [`crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L13193):**

  ```lm2
  archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the operator corresponding to length len2, to be used with
  crc32_combine_op(). len2 must be non-negative, otherwise zero is returned.

  </details>

  **C implementation:** [crc32.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-969)

  Source: [zlib.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1893) · [LMX adapter: archive.lm2:13183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13183) · [zlib.h:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1900) · [LMX adapter: archive.lm2:13183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13183)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b5abdd00091862fc).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12645)

  Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32. A CRC-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the crc. Pre- and post-conditioning (one's complement) is performed within this function so it shouldn't be done by the application.

  **Call shape [`crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12645):**

  ```lm2
  archive\zlib\crc32_z(input_crc input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage example:

  uLong crc = crc32(0L, Z_NULL, 0);

  while (read_buffer(buffer, length) != EOF) {
  crc = crc32(crc, buffer, length);
  }
  if (crc != original_crc) error();

  </details>

  **C implementation — source variants:** [crc32.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-508) · [crc32.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-626)

  Source: [zlib.h:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1859) · [LMX adapter: archive.lm2:12631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12631) · [zlib.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1876) · [LMX adapter: archive.lm2:12631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b0e53a585b0dc546).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L13139)

  ========================================================================= This function can be used by asm versions of crc32(), and to force the generation of the CRC tables in a threaded application.

  **Call shape [`get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L13139):**

  ```lm2
  archive\zlib\get_crc_table()
  ```

  **C implementation:** [crc32.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-482)

  Source: [crc32.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-478) · [zlib.h:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2046) · [LMX adapter: archive.lm2:13132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_556216ec025c953e).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L8791)

  **Call shape [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L8791):**

  ```lm2
  archive\miniz\crc32(input_crc input_ptr input_buf_len)
  ```

  **Implementation in header:** [miniz.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578) · [LMX adapter: archive.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8781)

  Source: [miniz.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578) · [LMX adapter: archive.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8781)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0506acf5bd86049).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:578 (miniz: crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-578) · [LMX adapter: archive.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8781)

- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8800)

  mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

  **Call shape [`mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8800):**

  ```lm2
  archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
  ```

  **C implementation — source variants:** [miniz.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-70) · [miniz.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-95)

  Source: [miniz.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-253) · [LMX adapter: archive.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8781) · [miniz.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-254) · [LMX adapter: archive.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8781)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21c948acc80dbbdd).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:254 (miniz: mz_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-254) · [LMX adapter: archive.lm2:8781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8781)

- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7586)

  **Call shape [`z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7586):**

  ```lm2
  archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
  ```

  **C implementation:** [7zCrc.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=en#line-377)

  Source: [7zCrc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=en#line-24) · [LMX adapter: archive.lm2:7580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7580)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7286ebdd682fea0).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L791)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L791):**

  ```lm2
  archive\kuba_zip\zip_entry_crc32(input_zip)
  ```

  **C implementation:** [zip.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2393)

  Source: [zip.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-362) · [LMX adapter: archive.lm2:784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-784) · [zip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-369) · [LMX adapter: archive.lm2:784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-784)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f38e3feb24123668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:369 (kuba_zip: zip_entry_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-369) · [LMX adapter: archive.lm2:784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-784)

- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L12609)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Call shape [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L12609):**

  ```lm2
  archive\zlib\crc32(input_crc input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Combine two Adler-32 checksums into one.  For two sequences of bytes, seq1
  and seq2 with lengths len1 and len2, Adler-32 checksums were calculated for
  each, adler1 and adler2.  adler32_combine() returns the Adler-32 checksum of
  seq1 and seq2 concatenated, requiring only adler1, adler2, and len2.  Note
  that the z_off_t type (like off_t) is a signed integer.  If len2 is
  negative, the result has no meaning or utility.

  </details>

  **C implementation:** [crc32.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=en#line-946)

  Source: [zlib.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1846) · [LMX adapter: archive.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12598) · [zlib.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1858) · [LMX adapter: archive.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12598)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_339deaaf0dc42c50).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

<a id="example-capi_bbee104113a18a45"></a>
#### LMX example · `CrcCalc`

Call `CrcGenerateTable` once before the first CRC-32 calculation. The buffer `digits` contains the nine ASCII bytes `123456789`.

```lm2
BlockChecksum:
    const: @: digits
    return: archive\lzma_sdk\UInt32_Z7_FASTCALL
    run:
        size_t: byteCount := 9
        return: archive\lzma_sdk\CrcCalc(digits byteCount)
```

The checksum is `0xCBF43926`. Including a trailing zero byte would change it.

[`CrcCalc`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbee104113a18a45) · [Reference inputs](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L54) · [Call check](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L68)

**Practical examples**

- [Prepare samples with a delta filter](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#scenario-more_data_lzma_delta)

<a id="example-capi_21c948acc80dbbdd"></a>
#### LMX example · `mz_crc32`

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

[`mz_crc32`](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21c948acc80dbbdd) · [Reference inputs](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L72)

**Practical examples**

- [Write and read a named ZIP entry in memory](../../docs/core_catalog/bindings/help/systems_miniz.md#scenario-miniz-memory-zip)
- [Compress a raw DEFLATE stream](../../docs/core_catalog/bindings/help/systems_miniz.md#scenario-miniz-raw-deflate)

### Adler-32

| Arguments | Meaning and use |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `adler` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12680)

  **Call shape [`adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12680):**

  ```lm2
  archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [adler32.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-158)

  Source: [zlib.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2030) · [LMX adapter: archive.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12671) · [adler32.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_dcae325360586b57).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12659)

  **Call shape [`adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12659):**

  ```lm2
  archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [adler32.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-162)

  Source: [zlib.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1993) · [LMX adapter: archive.lm2:12650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12650) · [adler32.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6f13e96144726dd7).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12627)

  Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum. An Adler-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the checksum.

  **Call shape [`adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12627):**

  ```lm2
  archive\zlib\adler32_z(input_adler input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An Adler-32 checksum is almost as reliable as a CRC-32 but can be computed
  much faster.

  Usage example:

  uLong adler = adler32(0L, Z_NULL, 0);

  while (read_buffer(buffer, length) != EOF) {
  adler = adler32(adler, buffer, length);
  }
  if (adler != original_adler) error();

  </details>

  **C implementation:** [adler32.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-61)

  Source: [zlib.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1820) · [LMX adapter: archive.lm2:12614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12614) · [zlib.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1839) · [LMX adapter: archive.lm2:12614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7c929f7e26849776).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L8768)

  **Call shape [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L8768):**

  ```lm2
  archive\miniz\adler32(input_adler input_ptr input_buf_len)
  ```

  **Implementation in header:** [miniz.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583) · [LMX adapter: archive.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8758)

  Source: [miniz.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583) · [LMX adapter: archive.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8758)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59c05919ff2347f).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:583 (miniz: adler32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-583) · [LMX adapter: archive.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8758)

- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8777)

  mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

  **Call shape [`mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8777):**

  ```lm2
  archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ------------------- zlib-style API's

  </details>

  **C implementation:** [miniz.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-40)

  Source: [miniz.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-38) · [miniz.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-249) · [LMX adapter: archive.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8758)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b8b4c65c54f7017d).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:250 (miniz: mz_adler32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-250) · [LMX adapter: archive.lm2:8758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8758)

- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10367)

  **Call shape [`tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10367):**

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

  **C implementation:** [miniz_tdef.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1381)

  Source: [miniz_tdef.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-179) · [LMX adapter: archive.lm2:10361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10361)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f35053ed03415d0f).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:179 (miniz: tdefl_get_adler32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-179) · [LMX adapter: archive.lm2:10361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10361)

- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L12594)

  These functions are not related to compression but are exported anyway because they might be useful in applications using the compression library.

  **Call shape [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L12594):**

  ```lm2
  archive\zlib\adler32(input_adler input_buf input_len)
  ```

  **C implementation:** [adler32.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=en#line-128)

  Source: [zlib.h:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1813) · [LMX adapter: archive.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12582) · [zlib.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1819) · [LMX adapter: archive.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8a8201965bb8d0b4).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Adler-32](https://en.wikipedia.org/wiki/Adler-32) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

  <a id="scenario-zlib-incremental-adler"></a>
  **Update Adler-32 while reading chunks**

  Read “Wikipedia” in three chunks: “Wi”, “kipe” and “dia”, carrying the Adler-32 state forward.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  ZlibIncrementalAdler:
      return: int
      run:
          []uchar: message := [87 105 107 105 112 101 100 105 97]
          archive\zlib\uLong: state := archive\zlib\adler32(0 0 0)
          state := archive\zlib\adler32(state @message[0] 2)
          archive\zlib\uLong: prefix := state
          if: archive\zlib\adler32(state @message[2] 0) != prefix
              return: 1
          state := archive\zlib\adler32(state @message[2] 4)
          state := archive\zlib\adler32(state @message[6] 3)
          if: state != archive\zlib\adler32(1 @message[0] 9) || state != 0x11e60398
              return: 1
          Standard\puts("zlib-incremental-adler: ok")
          return: 0
  ```

  The final value 0x11E60398 matches the whole-message checksum. An empty chunk leaves the state unchanged.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-incremental-adler.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-incremental-adler.lm3&lang=en&ref=main#line-1)

### xxHash hashing

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr holds a streaming hash, and seed sets its initial value. copyState copies state; canonical conversions translate hash values to and from a portable byte representation. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1553)

  Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input". The memory between input & input+length must be valid (allocated and read-accessible). "seed" can be used to alter the result predictably. Speed on Core 2 Duo @ 3 GHz (single thread, SMHasher benchmark) : 5.4 GB/s

  **Call shape [`XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1553):**

  ```lm2
  archive\lz4\XXH32(input_input input_length input_seed)
  ```

  **C implementation:** [xxhash.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-392)

  Source: [xxhash.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-164) · [LMX adapter: archive.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1541) · [xxhash.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-169) · [LMX adapter: archive.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1541)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_333a3dcb43470d1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:169 (lz4: XXH32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-169) · [LMX adapter: archive.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1541)

- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2232)

  Default XXH result types are basic unsigned 32 and 64 bits. The canonical representation follows human-readable write convention, aka big-endian (large digits first). These functions allow transformation of hash result into and from its canonical format. This way, hash values can be written into a file or buffer, remaining comparable across different systems.

  **Call shape [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2232):**

  ```lm2
  archive\lz4\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  **C implementation:** [xxhash.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-565)

  Source: [xxhash.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-559) · [xxhash.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-205) · [LMX adapter: archive.lm2:2222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_74b63ddd20e0abce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:205 (lz4: XXH32_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-205) · [LMX adapter: archive.lm2:2222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2222)

- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2257)

  **Call shape [`XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2257):**

  ```lm2
  archive\lz4\XXH32_copyState(input_dst_state input_src_state)
  ```

  **C implementation:** [xxhash.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-432)

  Source: [xxhash.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-175) · [LMX adapter: archive.lm2:2251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2251)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_839cae9e58b5db87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:175 (lz4: XXH32_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-175) · [LMX adapter: archive.lm2:2251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2251)

- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2716)

  ====== Hash streaming ======

  **Call shape [`XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2716):**

  ```lm2
  archive\lz4\XXH32_createState()
  ```

  **C implementation:** [xxhash.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-422)

  Source: [xxhash.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-420) · [xxhash.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-173) · [LMX adapter: archive.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2710)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2bc8cd91c141b3fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:173 (lz4: XXH32_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-173) · [LMX adapter: archive.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2710)

- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2934)

  **Call shape [`XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2934):**

  ```lm2
  archive\lz4\XXH32_digest(input_statePtr)
  ```

  **C implementation:** [xxhash.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-546)

  Source: [xxhash.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-179) · [LMX adapter: archive.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_020d9f7dd118c06e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:179 (lz4: XXH32_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-179) · [LMX adapter: archive.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2928)

- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2867)

  **Call shape [`XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2867):**

  ```lm2
  archive\lz4\XXH32_freeState(input_statePtr)
  ```

  **C implementation:** [xxhash.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-426)

  Source: [xxhash.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-174) · [LMX adapter: archive.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2862)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_83575a233cf6f418).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:174 (lz4: XXH32_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-174) · [LMX adapter: archive.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2862)

- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2923)

  **Call shape [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2923):**

  ```lm2
  archive\lz4\XXH32_hashFromCanonical(input_src)
  ```

  **C implementation:** [xxhash.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-572)

  Source: [xxhash.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-206) · [LMX adapter: archive.lm2:2918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2918)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e2a6119f38bb68b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:206 (lz4: XXH32_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-206) · [LMX adapter: archive.lm2:2918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2918)

- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2269)

  **Call shape [`XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2269):**

  ```lm2
  archive\lz4\XXH32_reset(input_statePtr input_seed)
  ```

  **C implementation:** [xxhash.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-437)

  Source: [xxhash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-177) · [LMX adapter: archive.lm2:2262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2262)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a0f7e7b9b288a477).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:177 (lz4: XXH32_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-177) · [LMX adapter: archive.lm2:2262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2262)

- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2246)

  **Call shape [`XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2246):**

  ```lm2
  archive\lz4\XXH32_update(input_statePtr input_input input_length)
  ```

  **C implementation:** [xxhash.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-515)

  Source: [xxhash.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-178) · [LMX adapter: archive.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2237)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4ad88edf4fda95e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:178 (lz4: XXH32_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-178) · [LMX adapter: archive.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2237)

- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1570)

  Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably. This function runs faster on 64-bit systems, but slower on 32-bit systems (see benchmark).

  **Call shape [`XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1570):**

  ```lm2
  archive\lz4\XXH64(input_input input_length input_seed)
  ```

  **C implementation:** [xxhash.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-855)

  Source: [xxhash.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-221) · [LMX adapter: archive.lm2:1558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1558) · [xxhash.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-226) · [LMX adapter: archive.lm2:1558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1558)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_13faa360c257c582).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:226 (lz4: XXH64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-226) · [LMX adapter: archive.lm2:1558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1558)

- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2281)

  ====== Canonical representation ======

  **Call shape [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2281):**

  ```lm2
  archive\lz4\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  **C implementation:** [xxhash.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1018)

  Source: [xxhash.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1016) · [xxhash.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-240) · [LMX adapter: archive.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2274)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4850cb63b001141c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:240 (lz4: XXH64_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-240) · [LMX adapter: archive.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2274)

- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2306)

  **Call shape [`XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2306):**

  ```lm2
  archive\lz4\XXH64_copyState(input_dst_state input_src_state)
  ```

  **C implementation:** [xxhash.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-893)

  Source: [xxhash.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-232) · [LMX adapter: archive.lm2:2300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2300)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_eb9459af6144c1f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:232 (lz4: XXH64_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-232) · [LMX adapter: archive.lm2:2300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2300)

- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2725)

  ====== Hash Streaming ======

  **Call shape [`XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2725):**

  ```lm2
  archive\lz4\XXH64_createState()
  ```

  **C implementation:** [xxhash.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-883)

  Source: [xxhash.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-881) · [xxhash.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-230) · [LMX adapter: archive.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2719)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a45be822702e4ae1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:230 (lz4: XXH64_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-230) · [LMX adapter: archive.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2719)

- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2955)

  **Call shape [`XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2955):**

  ```lm2
  archive\lz4\XXH64_digest(input_statePtr)
  ```

  **C implementation:** [xxhash.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1005)

  Source: [xxhash.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-236) · [LMX adapter: archive.lm2:2949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2949)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c568af6e247c2597).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:236 (lz4: XXH64_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-236) · [LMX adapter: archive.lm2:2949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2949)

- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2877)

  **Call shape [`XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2877):**

  ```lm2
  archive\lz4\XXH64_freeState(input_statePtr)
  ```

  **C implementation:** [xxhash.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-887)

  Source: [xxhash.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-231) · [LMX adapter: archive.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2872)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e62966bfeb11cfe7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:231 (lz4: XXH64_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-231) · [LMX adapter: archive.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2872)

- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2944)

  **Call shape [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2944):**

  ```lm2
  archive\lz4\XXH64_hashFromCanonical(input_src)
  ```

  **C implementation:** [xxhash.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-1025)

  Source: [xxhash.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-241) · [LMX adapter: archive.lm2:2939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2939)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6dc86d289022441e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:241 (lz4: XXH64_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-241) · [LMX adapter: archive.lm2:2939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2939)

- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2318)

  **Call shape [`XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2318):**

  ```lm2
  archive\lz4\XXH64_reset(input_statePtr input_seed)
  ```

  **C implementation:** [xxhash.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-898)

  Source: [xxhash.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-234) · [LMX adapter: archive.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2311)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_882563d7a1ae60e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:234 (lz4: XXH64_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-234) · [LMX adapter: archive.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2311)

- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2295)

  **Call shape [`XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2295):**

  ```lm2
  archive\lz4\XXH64_update(input_statePtr input_input input_length)
  ```

  **C implementation:** [xxhash.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-971)

  Source: [xxhash.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-235) · [LMX adapter: archive.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2286)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2d6bc3e529cc381f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:235 (lz4: XXH64_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-235) · [LMX adapter: archive.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2286)

- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2748)

  ************************************ Version *************************************

  **Call shape [`XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2748):**

  ```lm2
  archive\lz4\XXH_versionNumber()
  ```

  <a id="worked-capi_06f3187ba047c0ca"></a>
  **LMX example · `XXH_versionNumber`**

  Compare the version number with a previously recorded `expectedVersion`.

  ```lm2
  uint: versionCode := archive\lz4\XXH_versionNumber()
  int: sameVersion := versionCode = expectedVersion
  ```

  If they differ, both numbers remain available for display.

  **C implementation:** [xxhash.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=en#line-257)

  Source: [xxhash.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-149) · [LMX adapter: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2728) · [xxhash.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-156) · [LMX adapter: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2728)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06f3187ba047c0ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: xxhash.h:156 (lz4: XXH_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=en#line-156) · [LMX adapter: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2728)

### SHA hashing

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `p`, `digest`, `algo` | SHA state, the final-digest buffer and an algorithm variant identifier where accepted by the operation. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6613)

  **Call shape [`CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6613):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA()
  ```

  **C implementation:** [CpuArch.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-474)

  Source: [CpuArch.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-689) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c05ee90bf75eca6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6619)

  BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Call shape [`CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6619):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA1()
  ```

  **C implementation:** [CpuArch.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-853)

  Source: [CpuArch.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-840) · [CpuArch.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-704) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4a61c69e3932e676).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6624)

  **Call shape [`CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6624):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA2()
  ```

  **C implementation:** [CpuArch.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-854)

  Source: [CpuArch.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-705) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_604b8db1da78dfef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6629)

  **Call shape [`CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6629):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA512()
  ```

  **C implementation — source variants:** [CpuArch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-488) · [CpuArch.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-835)

  Source: [CpuArch.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-690) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d09769f6217928f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6705)

  call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

  **Call shape [`Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6705):**

  ```lm2
  archive\lzma_sdk\Sha256Prepare()
  ```

  Source: [Sha256.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-77) · [LMX adapter: archive.lm2:6689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689) · [Sha256.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-82) · [LMX adapter: archive.lm2:6689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6058ff26ea4d79ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5735)

  **Call shape [`Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5735):**

  ```lm2
  archive\lzma_sdk\Sha256_Final(input_p input_digest)
  ```

  Source: [Sha256.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-70) · [LMX adapter: archive.lm2:5729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5729)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1bf0462f6e2bb8cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7301)

  **Call shape [`Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7301):**

  ```lm2
  archive\lzma_sdk\Sha256_Init(input_p)
  ```

  Source: [Sha256.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-68) · [LMX adapter: archive.lm2:7297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7297)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cac6b8088009928a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7306)

  **Call shape [`Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7306):**

  ```lm2
  archive\lzma_sdk\Sha256_InitState(input_p)
  ```

  Source: [Sha256.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-67) · [LMX adapter: archive.lm2:7297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7297)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_417b3d3b006effd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5763)

  Sha256_SetFunction()

  **Result:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
  1 - func_UpdateBlocks was set according (algo) value.

  **Call shape [`Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5763):**

  ```lm2
  archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
  ```

  <a id="worked-capi_ff5051eb8ecbf20d"></a>
  **LMX example · `Sha256_SetFunction`**

  Collect the inputs of `Sha256_SetFunction` in one method description.

  ```lm2
  ReadSha256SetFunction:
      @archive\lzma_sdk\CSha256: p
      uint: algo
      return: archive\lzma_sdk\BoolInt
      run:
          return: archive\lzma_sdk\Sha256_SetFunction(p algo)
  ```

  Calling `run` yields a `BoolInt` value that another method of the same input type can receive.

  Source: [Sha256.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-58) · [LMX adapter: archive.lm2:5753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5753) · [Sha256.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-65) · [LMX adapter: archive.lm2:5753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5753)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ff5051eb8ecbf20d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5748)

  **Call shape [`Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5748):**

  ```lm2
  archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
  ```

  Source: [Sha256.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=en#line-69) · [LMX adapter: archive.lm2:5740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5740)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1847108accd55c54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
