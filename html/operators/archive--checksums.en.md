# Checksums

Checksums — the LZMA SDK, miniz, xxHash, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L189) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L2748) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L9878) | DEFLATE/zlib compression with checksums and streaming state. |
| xxHash | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L838) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L6768) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-checksums"></a>
## Checksums

A one-shot function checks a whole buffer. Incremental variants update state over successive chunks; initialization and finalization depend on the algorithm. CRC, Adler, xxHash and SHA use distinct states and results.

### CRC and combining checksums

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `crc`, `crc1`, `crc2`, `op` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L5194)

  **Call shape [`CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L5194):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRC32()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95ae6796c331c2a8).

- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5279)

  extern UInt64 g_Crc64Table[];

  **Call shape [`Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5279):**

  ```lm2
  archive\lzma_sdk\Crc64GenerateTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bdf8aa0eb25c6746).

- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L3472)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Call shape [`Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L3472):**

  ```lm2
  archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d653177390a6a770).

- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L3634)

  **Call shape [`CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L3634):**

  ```lm2
  archive\lzma_sdk\CrcCalc(input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbee104113a18a45).

- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5296)

  Call CrcGenerateTable one time before other CRC functions

  **Call shape [`CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5296):**

  ```lm2
  archive\lzma_sdk\CrcGenerateTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_191acfa161c0b61d).

- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L3431)

  **Call shape [`CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L3431):**

  ```lm2
  archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab260654a8551074).

- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10502)

  **Call shape [`crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10502):**

  ```lm2
  archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1ed8b56517cc7169).

- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10481)

  **Call shape [`crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10481):**

  ```lm2
  archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a41f845b98b94ab5).

- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L10050)

  **Call shape [`crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L10050):**

  ```lm2
  archive\zlib\crc32_combine_gen(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1edb3d5c722d3869).

- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L10040)

  **Call shape [`crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L10040):**

  ```lm2
  archive\zlib\crc32_combine_gen64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_593e8de0636544ff).

- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L10017)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Call shape [`crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L10017):**

  ```lm2
  archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b5abdd00091862fc).

- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L10460)

  Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32. A CRC-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the crc. Pre- and post-conditioning (one's complement) is performed within this function so it shouldn't be done by the application.

  **Call shape [`crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L10460):**

  ```lm2
  archive\zlib\crc32_z(input_crc input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b0e53a585b0dc546).

- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L11106)

  ========================================================================= This function can be used by asm versions of crc32(), and to force the generation of the CRC tables in a threaded application.

  **Call shape [`get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L11106):**

  ```lm2
  archive\zlib\get_crc_table()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_556216ec025c953e).

- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L7359)

  **Call shape [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L7359):**

  ```lm2
  archive\miniz\crc32(input_crc input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0506acf5bd86049).

- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L7367)

  mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

  **Call shape [`mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L7367):**

  ```lm2
  archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21c948acc80dbbdd).

- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L6072)

  **Call shape [`z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L6072):**

  ```lm2
  archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7286ebdd682fea0).

- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L300)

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

  **Call shape [`zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L300):**

  ```lm2
  archive\kuba_zip\zip_entry_crc32(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f38e3feb24123668).

- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L10426)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Call shape [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L10426):**

  ```lm2
  archive\zlib\crc32(input_crc input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_339deaaf0dc42c50).

<a id="example-capi_bbee104113a18a45"></a>
#### Call template: `archive\CrcCalc`

Compute the standard CRC-32 checksum of the nine ASCII bytes 123456789.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_archives_lzma_sdk_readonly_void_f4aa7d48b3: data
        size_t: size
        return: c.lmx_archives_lzma_sdk_UInt32_Z7_FASTCALL_57be016707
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

[LMX example](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L53) · [LMX test](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L67)

Test execution status: `NOT_RUN`.

<a id="example-capi_21c948acc80dbbdd"></a>
#### Call template: `archive\mz_crc32`

Calculate the finalized CRC-32 of ASCII 123456789.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.mz_ulong: crc
        c.lmx_systems_miniz_readonly_unsigned_char_35cfb557ab: ptr
        size_t: buf_len
        return: c.mz_ulong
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

[LMX example](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L71)

Test execution status: `NOT_RUN`.

### Adler-32

| Arguments | Meaning and use |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `adler` | The preceding checksum when continuing a calculation; combine takes the checksums of two parts and the second part’s length to compute their concatenation checksum. |
| `arg1`, `arg2`, `arg3` | In unnamed zlib declarations, crc32_combine/adler32_combine positions mean the first checksum, the second checksum and the second part’s length; crc32/adler32 positions mean initial checksum, buffer and its length. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10495)

  **Call shape [`adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10495):**

  ```lm2
  archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_dcae325360586b57).

- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10474)

  **Call shape [`adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10474):**

  ```lm2
  archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6f13e96144726dd7).

- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L10443)

  Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum. An Adler-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the checksum.

  **Call shape [`adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L10443):**

  ```lm2
  archive\zlib\adler32_z(input_adler input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7c929f7e26849776).

- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L7338)

  **Call shape [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L7338):**

  ```lm2
  archive\miniz\adler32(input_adler input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59c05919ff2347f).

- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L7346)

  mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

  **Call shape [`mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L7346):**

  ```lm2
  archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b8b4c65c54f7017d).

- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8528)

  **Call shape [`tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8528):**

  ```lm2
  archive\miniz\tdefl_get_adler32(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f35053ed03415d0f).

- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L10412)

  These functions are not related to compression but are exported anyway because they might be useful in applications using the compression library.

  **Call shape [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L10412):**

  ```lm2
  archive\zlib\adler32(input_adler input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8a8201965bb8d0b4).

### xxHash hashing

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr holds a streaming hash, and seed sets its initial value. copyState copies state; canonical conversions translate hash values to and from a portable byte representation. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1279)

  Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input". The memory between input & input+length must be valid (allocated and read-accessible). "seed" can be used to alter the result predictably. Speed on Core 2 Duo @ 3 GHz (single thread, SMHasher benchmark) : 5.4 GB/s

  **Call shape [`XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1279):**

  ```lm2
  archive\lz4\XXH32(input_input input_length input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_333a3dcb43470d1b).

- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2067)

  Default XXH result types are basic unsigned 32 and 64 bits. The canonical representation follows human-readable write convention, aka big-endian (large digits first). These functions allow transformation of hash result into and from its canonical format. This way, hash values can be written into a file or buffer, remaining comparable across different systems.

  **Call shape [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2067):**

  ```lm2
  archive\lz4\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_74b63ddd20e0abce).

- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2078)

  **Call shape [`XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2078):**

  ```lm2
  archive\lz4\XXH32_copyState(input_dst_state input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_839cae9e58b5db87).

- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2372)

  ====== Hash streaming ======

  **Call shape [`XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2372):**

  ```lm2
  archive\lz4\XXH32_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2bc8cd91c141b3fd).

- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L922)

  **Call shape [`XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L922):**

  ```lm2
  archive\lz4\XXH32_digest(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_020d9f7dd118c06e).

- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2518)

  **Call shape [`XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2518):**

  ```lm2
  archive\lz4\XXH32_freeState(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_83575a233cf6f418).

- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L912)

  **Call shape [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L912):**

  ```lm2
  archive\lz4\XXH32_hashFromCanonical(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e2a6119f38bb68b7).

- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2104)

  **Call shape [`XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2104):**

  ```lm2
  archive\lz4\XXH32_reset(input_statePtr input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a0f7e7b9b288a477).

- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2092)

  **Call shape [`XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2092):**

  ```lm2
  archive\lz4\XXH32_update(input_statePtr input_input input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4ad88edf4fda95e9).

- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1262)

  Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably. This function runs faster on 64-bit systems, but slower on 32-bit systems (see benchmark).

  **Call shape [`XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1262):**

  ```lm2
  archive\lz4\XXH64(input_input input_length input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_13faa360c257c582).

- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2116)

  ====== Canonical representation ======

  **Call shape [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2116):**

  ```lm2
  archive\lz4\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4850cb63b001141c).

- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2127)

  **Call shape [`XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2127):**

  ```lm2
  archive\lz4\XXH64_copyState(input_dst_state input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_eb9459af6144c1f8).

- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2381)

  ====== Hash Streaming ======

  **Call shape [`XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2381):**

  ```lm2
  archive\lz4\XXH64_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a45be822702e4ae1).

- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L942)

  **Call shape [`XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L942):**

  ```lm2
  archive\lz4\XXH64_digest(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c568af6e247c2597).

- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2528)

  **Call shape [`XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2528):**

  ```lm2
  archive\lz4\XXH64_freeState(input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e62966bfeb11cfe7).

- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L932)

  **Call shape [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L932):**

  ```lm2
  archive\lz4\XXH64_hashFromCanonical(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6dc86d289022441e).

- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2153)

  **Call shape [`XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2153):**

  ```lm2
  archive\lz4\XXH64_reset(input_statePtr input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_882563d7a1ae60e3).

- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2141)

  **Call shape [`XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2141):**

  ```lm2
  archive\lz4\XXH64_update(input_statePtr input_input input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2d6bc3e529cc381f).

- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2404)

  ************************************ Version *************************************

  **Call shape [`XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2404):**

  ```lm2
  archive\lz4\XXH_versionNumber()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06f3187ba047c0ca).

### SHA hashing

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size` | Bytes to checksum and their byte length. A streaming update adds this chunk to the accumulated state. |
| `p`, `digest`, `algo` | SHA state, the final-digest buffer and an algorithm variant identifier where accepted by the operation. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L5214)

  **Call shape [`CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L5214):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c05ee90bf75eca6f).

- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L5220)

  BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Call shape [`CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L5220):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA1()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4a61c69e3932e676).

- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L5225)

  **Call shape [`CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L5225):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_604b8db1da78dfef).

- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L5230)

  **Call shape [`CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L5230):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA512()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d09769f6217928f5).

- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L5315)

  call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

  **Call shape [`Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L5315):**

  ```lm2
  archive\lzma_sdk\Sha256Prepare()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6058ff26ea4d79ba).

- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L4572)

  **Call shape [`Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L4572):**

  ```lm2
  archive\lzma_sdk\Sha256_Final(input_p input_digest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1bf0462f6e2bb8cd).

- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L5882)

  **Call shape [`Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L5882):**

  ```lm2
  archive\lzma_sdk\Sha256_Init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cac6b8088009928a).

- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L5887)

  **Call shape [`Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L5887):**

  ```lm2
  archive\lzma_sdk\Sha256_InitState(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_417b3d3b006effd9).

- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L4587)

  Sha256_SetFunction()

  **Result:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
  1 - func_UpdateBlocks was set according (algo) value.

  **Call shape [`Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L4587):**

  ```lm2
  archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ff5051eb8ecbf20d).

- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L4561)

  **Call shape [`Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L4561):**

  ```lm2
  archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1847108accd55c54).

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
