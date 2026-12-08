# Archive entries and files

Archive entries and files — the LZ4, LZMA SDK, microtar, miniz, MiniZip, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L269) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3208) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12007) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L958) | Fast lossless block compression. |
| microtar | [Help](../../docs/core_catalog/bindings/systems_microtar.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8163) | A small TAR reader/writer with explicit read, write, seek and close callbacks. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L10699) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-archives"></a>
## Archive entries and files

An archive contains named entries with sizes and data. Open the archive, then select an entry; close the entry before closing the archive. gzip streams and TAR archives have their own reading and completion operations.

### Opening entries and accessing their contents

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `file`, `zip`, `tar`, `pArchive_filename` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `filename`, `file_index`, `pArchive_name`, `pFilename`, `name`, `entryname`, `src_file_index` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `buf_size`, `pBuf`, `buf`, `size`, `bufsize`, `data`, `pvBuf`, `ptr` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `flags`, `method`, `level`, `raw`, `level_and_flags`, `password`, `zip64`, `windowBits` | Entry format and settings: compression method and level, flags, raw/ZIP64 mode and protection settings where supported by the operation. |
| `zipfi`, `h` | Entry or archive headers and metadata. Get operations receive result storage; text-buffer capacity bounds the written name or comment. |
| `comment`, `extrafield_local`, `size_extrafield_local`, `extrafield_global`, `size_extrafield_global`, `pComment`, `comment_size` | A ZIP comment and extra fields. Each field is supplied with its own length. |
| `pCallback`, `pOpaque`, `read_callback`, `callback_opaque`, `on_extract`, `arg` | A read or extraction callback and the data passed back to that callback by the archive API. |

- [`archive\mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8221)

  **Call shape [`mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8221):**

  ```lm2
  archive\microtar\mtar_find(input_tar input_name input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-244)

  Source: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_11a12f4594220cea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_find](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

- [`archive\mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8339)

  **Call shape [`mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8339):**

  ```lm2
  archive\microtar\mtar_next(input_tar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-230)

  Source: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_d1ae9b003cb45e02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_next](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8263)

  **Call shape [`mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8263):**

  ```lm2
  archive\microtar\mtar_read_data(input_tar input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-290)

  Source: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_423c7d59fa1ed388).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_read_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8287)

  **Call shape [`mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8287):**

  ```lm2
  archive\microtar\mtar_read_header(input_tar input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-270)

  Source: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_77ed8f2eca2347c3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_read_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8249)

  **Call shape [`mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8249):**

  ```lm2
  archive\microtar\mtar_write_data(input_tar input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-357)

  Source: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_a77791e16179c5fb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8193)

  **Call shape [`mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8193):**

  ```lm2
  archive\microtar\mtar_write_dir_header(input_tar input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-345)

  Source: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_5d1c70396ff66794).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_dir_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8235)

  **Call shape [`mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8235):**

  ```lm2
  archive\microtar\mtar_write_file_header(input_tar input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-332)

  Source: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_b20585f4eb9815a5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_file_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8275)

  **Call shape [`mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8275):**

  ```lm2
  archive\microtar\mtar_write_header(input_tar input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-323)

  Source: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_6d312216e6c118e2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9171)

  **Call shape [`mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9171):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2099)

  Source: [miniz_zip.h:313](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0a7e6b12cbd734fc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_iter_new](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)

- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9144)

  **Call shape [`mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9144):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1962)

  Source: [miniz_zip.h:309](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3c403419bfe8ba2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)

- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9251)

  **Call shape [`mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9251):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2333)

  Source: [miniz_zip.h:325](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_274a0399d14e2618).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)

- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8973)

  **Call shape [`mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8973):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2311)

  Source: [miniz_zip.h:321](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0ba2680377fa30b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)

- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9340)

  **Call shape [`mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9340):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1750)

  Source: [miniz_zip.h:305](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_256f055ca4bbe4ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)

- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9302)

  **Call shape [`mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9302):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1709)

  Source: [miniz_zip.h:299](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d66a0a92147ec435).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)

- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9324)

  **Call shape [`mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9324):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1696)

  Source: [miniz_zip.h:295](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8bfd2ca7927e2929).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_file_to_mem_no_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)

- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10358)

  **Call shape [`mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10358):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2228)

  Source: [miniz_zip.h:315](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1e1886203588749f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_iter_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)

- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9520)

  Extract a file iteratively

  **Call shape [`mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9520):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1971)

  Source: [miniz_zip.h:311](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L311) · [miniz_zip.h:312](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_787cc5e02ce1c355).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_iter_new](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)

- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9749)

  **Call shape [`mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9749):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2111)

  Source: [miniz_zip.h:314](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0ea483ef97211220).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_iter_read](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)

- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9490)

  Extracts a archive file using a callback function to output the file's data.

  **Call shape [`mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9490):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1762)

  Source: [miniz_zip.h:307](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L307) · [miniz_zip.h:308](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_a70757ed9760c2f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)

- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9537)

  Extracts a archive file starting at the current position in the destination FILE stream.

  **Call shape [`mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9537):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2320)

  Source: [miniz_zip.h:323](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L323) · [miniz_zip.h:324](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c50dc4a3c9cd1dc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)

- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9471)

  This function only extracts files, not archive directory records.

  **Call shape [`mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9471):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2277)

  Source: [miniz_zip.h:319](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L319) · [miniz_zip.h:320](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1ef9142980cb1ef6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)

- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9629)

  Returns NULL and sets the last error on failure.

  **Call shape [`mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9629):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1714)

  Source: [miniz_zip.h:303](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L303) · [miniz_zip.h:304](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b6d82fc62d83f0ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)

- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9556)

  Extracts a archive file to a memory buffer.

  **Call shape [`mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9556):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1704)

  Source: [miniz_zip.h:297](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L297) · [miniz_zip.h:298](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5f7cff571d993140).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)

- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9579)

  There must be at least enough room on the stack to store the inflator's state (~34KB or so).

  **Call shape [`mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9579):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1691)

  Source: [miniz_zip.h:293](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L293) · [miniz_zip.h:294](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4557f8f117573eef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_extract_to_mem_no_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)

- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9284)

  Like mz_zip_writer_add_file(), except the file data is read from the specified FILE stream.

  **Call shape [`mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9284):**

  ```lm2
  archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3925)

  Source: [miniz_zip.h:408](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L408) · [miniz_zip.h:409](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4b395dcb01a81447).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)

- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8957)

  level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

  **Call shape [`mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8957):**

  ```lm2
  archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3932)

  Source: [miniz_zip.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L405) · [miniz_zip.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9c7988bc4af24edd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406)

- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9690)

  This function fully clones the source file's compressed data (no recompression), along with its full filename, extra data (it may add or modify the zip64 local header extra data field), and the optional descriptor following the compressed data.

  **Call shape [`mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9690):**

  ```lm2
  archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4044)

  Source: [miniz_zip.c:4043](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4043) · [miniz_zip.h:415](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f8f87816cfd0bfa6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_from_zip_reader](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L416)

- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L9091)

  level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

  **Call shape [`mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L9091):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3081)

  Source: [miniz_zip.c:3080](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L3080) · [miniz_zip.h:385](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ad54bcfb5a8e1925).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L386)

- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L9034)

  uncomp_size/uncomp_crc32 are only used if the MZ_ZIP_FLAG_COMPRESSED_DATA flag is specified.

  **Call shape [`mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L9034):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3260)

  Source: [miniz_zip.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L389) · [miniz_zip.h:390](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ef1b429c0f61b7f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_mem_ex](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)

- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L9070)

  **Call shape [`mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L9070):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3266)

  Source: [miniz_zip.h:393](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c56c3269c554a3e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_mem_ex_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)

- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9126)

  File data is supplied via a read callback function. User mz_zip_writer_add_(c)file to add a file directly.

  **Call shape [`mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9126):**

  ```lm2
  archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3552)

  Source: [miniz_zip.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L398) · [miniz_zip.h:399](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_dc9aa06dd54011f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_add_read_buf_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)

- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11707)

  Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

  **Call shape [`unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11707):**

  ```lm2
  archive\minizip\unzCloseCurrentFile(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1867)

  Source: [unzip.c:1863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1863) · [unzip.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_060bf366faa7d41b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11726)

  for reading the content of the current zipfile, you can open it, read data from it, and close it (you can close it before reading all the file)

  **Call shape [`unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11726):**

  ```lm2
  archive\minizip\unzOpenCurrentFile(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1510)

  Source: [unzip.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L333) · [unzip.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_92019bb2d44087d9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L11069)

  Open for reading data the current file in the zipfile. password is a crypting password If there is no error, the return value is UNZ_OK.

  **Call shape [`unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L11069):**

  ```lm2
  archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1518)

  Source: [unzip.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L345) · [unzip.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_4bb39c54ace803a6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L11090)

  Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

  **Call shape [`unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L11090):**

  ```lm2
  archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1340)

  Source: [unzip.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1336) · [unzip.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_783ed20d27140428).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L11005)

  Open for reading data the current file in the zipfile. If there is no error, the return value is UNZ_OK.

  **Call shape [`unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L11005):**

  ```lm2
  archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1514)

  Source: [unzip.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L338) · [unzip.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_ef97593434351b20).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11237)

  Close the file in zip opened with unzOpenCurrentFile Return UNZ_CRCERROR if all the file was read but the CRC is not good

  **Call shape [`unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11237):**

  ```lm2
  archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1549)

  Source: [unzip.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1539) · [unzip.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_09af489c1808d665).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11535)

  **Call shape [`zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11535):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1578)

  Source: [zip.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7a03b01b20c55bee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11430)

  Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

  **Call shape [`zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11430):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1542)

  Source: [zip.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L176) · [zip.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_84de1cc0699c54b6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11396)

  **Call shape [`zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11396):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1554)

  Source: [zip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_5075e2554c4099b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11319)

  Same than zipOpenNewFileInZip, except if raw=1, we write raw file

  **Call shape [`zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11319):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1514)

  Source: [zip.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L223) · [zip.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0a60ca66d565f827).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11577)

  **Call shape [`zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11577):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1528)

  Source: [zip.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7534e31f1393b419).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11364)

  Same than zipOpenNewFileInZip2, except windowBits,memLevel,,strategy : see parameter strategy in deflateInit2

  **Call shape [`zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11364):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1499)

  Source: [zip.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L262) · [zip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1a19b90f198dc304).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11507)

  NOTE. When writing RAW the ZIP64 extended information in extrafield_local and extrafield_global needs to be stripped before calling this function it can be done with zipRemoveExtraInfoBlock

  **Call shape [`zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11507):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1275)

  Source: [zip.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L1267) · [zip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_3ef6beb11dd92c2a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11459)

  **Call shape [`zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11459):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1566)

  Source: [zip.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_780c5fa16b887faa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L731)

  Closes a zip entry, flushes buffer and releases resources.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Upstream usage excerpt:**

  ```c
      zip_close(zip);
      return 1;
    }
    if (zip_entry_fwrite(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot write '%s'\n", fname);
      zip_entry_close(zip);
      zip_close(zip);
      return 1;
    }
    zip_entry_close(zip);

    printf("  adding: %s\n", fname);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L731):**

  ```lm2
  archive\kuba_zip\zip_entry_close(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2098)

  Source: [zip.h:280](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L280) · [zip.h:287](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_a9d9a36d16d6e7df).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287)

- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L708)

  Extracts the current zip entry using a callback function (on_extract).

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L708):**

  ```lm2
  archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2906)

  Source: [zip.h:487](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L487) · [zip.h:498](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2c6db1713f7cb10c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)

- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L561)

  Extracts the current zip entry into output file.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Upstream usage excerpt:**

  ```c
    }
    fwrite(buf, 1, (size_t)n, fp);
    fclose(fp);
    free(buf);
  } else {
    if (zip_entry_fread(zip, fullpath) != 0) {
      fprintf(stderr, "  error: cannot extract '%s'\n", name);
      zip_entry_close(zip);
      continue;
    }
  }

  unsigned long long sz = zip_entry_size(zip);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L561):**

  ```lm2
  archive\kuba_zip\zip_entry_fread(input_zip input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2837)

  Source: [zip.h:477](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L477) · [zip.h:485](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_a5c7a6280c53f37b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_fread](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485)

- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L569)

  Compresses a file for the current zip entry.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Upstream usage excerpt:**

  ```c
  if (zip_entry_open(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
    zip_close(zip);
    return 1;
  }
  zip_entry_close(zip);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L569):**

  ```lm2
  archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2461)

  Source: [zip.h:404](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L404) · [zip.h:412](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_53802a76bc6d0a84).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_fwrite](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412)

- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L602)

  Extracts the current zip entry into a memory buffer using no memory allocation.

  **Result:** the return code - the number of bytes actually read on success.
  Otherwise a negative number (< 0) on error (e.g. bufsize is not
  large enough).

  **Call shape [`zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L602):**

  ```lm2
  archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2713)

  Source: [zip.h:436](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L436) · [zip.h:453](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2f6646e260c16e97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_noallocread](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)

- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L691)

  Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.

  **Result:** the return code - the number of bytes actually read on success.
  Otherwise a negative number (< 0) on error (e.g. offset is too
  large).

  **Call shape [`zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L691):**

  ```lm2
  archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2758)

  Source: [zip.h:456](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L456) · [zip.h:472](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_365c13157eb57695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_noallocreadwithoffset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)

- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L540)

  Opens an entry by name in the zip archive.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Upstream usage excerpt:**

  ```c
  }

  for (i = file_start; i < argc; i++) {
    const char *fname = argv[i];

    if (zip_entry_open(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
      zip_close(zip);
      return 1;
    }
    if (zip_entry_fwrite(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot write '%s'\n", fname);
      zip_entry_close(zip);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L540):**

  ```lm2
  archive\kuba_zip\zip_entry_open(input_zip input_entryname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2011)

  Source: [zip.h:238](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L238) · [zip.h:250](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_6b944e7fb95e80e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250)

- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L656)

  Opens a new entry by index in the zip archive.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Upstream usage excerpt:**

  ```c
  printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
  printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
         "----");

  for (i = 0; i < total; i++) {
    if (zip_entry_openbyindex(zip, (size_t)i) != 0)
      continue;

    const char *name = zip_entry_name(zip);
    if (!should_process(name, entries, nentries)) {
      zip_entry_close(zip);
      continue;
    }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L656):**

  ```lm2
  archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2019)

  Source: [zip.h:267](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L267) · [zip.h:278](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2395e31527190e2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_openbyindex](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278)

- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L548)

  Opens an entry by name in the zip archive.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L548):**

  ```lm2
  archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2015)

  Source: [zip.h:252](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L252) · [zip.h:264](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_b9101252565df1f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_opencasesensitive](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)

- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L619)

  Extracts the current zip entry into output buffer.

  **Result:** the return code - the number of bytes actually read on success.
  Otherwise a negative number (< 0) on error.

  **Upstream usage excerpt:**

  ```c
  }

  if (password) {
    void *buf = NULL;
    size_t bufsize = 0;
    ssize_t n = zip_entry_read(zip, &buf, &bufsize);
    if (n < 0) {
      fprintf(stderr, "  error: %s: %s\n", name, zip_strerror((int)n));
      zip_entry_close(zip);
      continue;
    }
    FILE *fp = fopen(fullpath, "wb");
    if (!fp) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L619):**

  ```lm2
  archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2679)

  Source: [zip.h:418](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L418) · [zip.h:433](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_4f17861b68c605b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_read](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433)

- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L585)

  Compresses an input buffer for the current zip entry.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L585):**

  ```lm2
  archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2407)

  Source: [zip.h:392](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L392) · [zip.h:401](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_7a31ad0555924465).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_write](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Call template: `archive\mtar_read_header`

Read an all-zero TAR header block and distinguish normal end-of-archive from a data header.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @archive\microtar\mtar_t: tar
        @archive\microtar\mtar_header_t: h
        return: int
        run:
            return: archive\mtar_read_header(tar h)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `tar` | A valid mtar_t with position zero and synchronous in-memory read/seek callbacks over at least 512 zero bytes. |
| `h` | An admitted writable mtar_header_t output object whose contents are ignored for MTAR_ENULLRECORD. |

Conditions of this example:

- The read callback supplies the entire requested header and returns MTAR_ESUCCESS; the seek callback accepts rewind to offset zero.
- The fixture owns both the memory-backed archive and output structure; no filesystem or network access is necessary.

The check expects the native result: `-7`.

[LMX example](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L66)

Test execution status: `NOT_RUN`.

### Entry names, sizes and lookup

| Arguments | Meaning and use |
| --- | --- |
| `file`, `zip`, `pZip` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `file_index`, `pFilename`, `fileIndex` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `pMem`, `size` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `szFileName`, `pfile_info`, `pglobal_info`, `fileNameBufferSize`, `szComment`, `commentBufferSize`, `pStat` | Entry or archive headers and metadata. Get operations receive result storage; text-buffer capacity bounds the written name or comment. |
| `file_pos`, `pos`, `folderIndex`, `offset`, `indexInFolder` | A saved position or index in the archive structure, used to revisit an entry or locate its contents. |

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6531)

  if dest == NULL, the return value specifies the required size of the buffer, in 16-bit characters, including the null-terminating character. if dest != NULL, the return value specifies the number of 16-bit characters that are written to the dest, including the null-terminating character.

  **Call shape [`SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6531):**

  ```lm2
  archive\lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zArcIn.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1680)

  Source: [7z.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L140) · [7z.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7915902e2274ebd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee)

  **Call form `SzArEx_GetFolderFullPackSize`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [7z.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc)

  **Call form `SzArEx_GetFolderStreamPos`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [7z.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10277)

  **Call shape [`mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10277):**

  ```lm2
  archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4828)

  Source: [miniz_zip.h:248](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ac5ab639c45b18fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_archive_file_start_offset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)

- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9612)

  Returns detailed information about an archive file entry.

  **Call shape [`mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9612):**

  ```lm2
  archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4871)

  Source: [miniz_zip.h:281](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L281) · [miniz_zip.h:282](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4eb6730c2964e017).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_file_stat](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)

- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9597)

  Returns the number of bytes written to pFilename, or if filename_buf_size is 0 this function returns the number of bytes needed to fully store the filename.

  **Call shape [`mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9597):**

  ```lm2
  archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4850)

  Source: [miniz_zip.h:272](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L272) · [miniz_zip.h:273](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_50d8d4d64180a519).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_get_filename](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)

- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10268)

  Returns the total number of files in the archive.

  **Call shape [`mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10268):**

  ```lm2
  archive\miniz\mz_zip_reader_get_num_files(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4816)

  Source: [miniz_zip.h:244](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L244) · [miniz_zip.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_e7b8bf4625e1259b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_get_num_files](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)

- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9369)

  MZ_TRUE if the archive file entry is a directory entry.

  **Call shape [`mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9369):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1250)

  Source: [miniz_zip.h:262](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L262) · [miniz_zip.h:263](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_32cb31bb1efc3d54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_is_file_a_directory](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)

- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9376)

  MZ_TRUE if the file is encrypted/strong encrypted.

  **Call shape [`mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9376):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1200)

  Source: [miniz_zip.h:265](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L265) · [miniz_zip.h:266](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_68da552852528ac2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_is_file_encrypted](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)

- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9384)

  MZ_TRUE if the compression method is supported, and the file is not encrypted, and the file is not a compressed patch file.

  **Call shape [`mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9384):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1214)

  Source: [miniz_zip.h:268](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L268) · [miniz_zip.h:269](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cb8be476965a67ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_is_file_supported](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)

- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9396)

  Validates an entire archive by calling mz_zip_validate_file() on each file.

  **Call shape [`mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9396):**

  ```lm2
  archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2566)

  Source: [miniz_zip.h:343](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L343) · [miniz_zip.h:344](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f8fbc6c1d3c1e544).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)

- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9506)

  It also validates that each file can be successfully uncompressed unless the MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY is specified.

  **Call shape [`mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9506):**

  ```lm2
  archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2351)

  Source: [miniz_zip.h:340](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L340) · [miniz_zip.h:341](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_40fd7c8600304036).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)

- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8550)

  **Call shape [`mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8550):**

  ```lm2
  archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2658)

  Source: [miniz_zip.h:349](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_2b04a0b726419578).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_file_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)

- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8627)

  Misc utils/helpers, valid for ZIP reading or writing

  **Call shape [`mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8627):**

  ```lm2
  archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2616)

  Source: [miniz_zip.h:346](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L346) · [miniz_zip.h:347](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6149d9992cf253b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_validate_mem_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)

- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11154)

  **Call shape [`unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11154):**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1019)

  Source: [unzip.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_658d1495b170d3e4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11130)

  Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

  **Call shape [`unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11130):**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1008)

  Source: [unzip.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1003) · [unzip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e4570cbb5862b97d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11166)

  **Call shape [`unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11166):**

  ```lm2
  archive\minizip\unzGetFilePos(input_file input_file_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1201)

  Source: [unzip.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_33db17ed768f4f15).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11104)

  typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset in file ZPOS64_T num_of_file; // # of file } unz_file_pos;

  **Call shape [`unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11104):**

  ```lm2
  archive\minizip\unzGetFilePos64(input_file input_file_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1186)

  Source: [unzip.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1178) · [unzip.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_96ab2e37489b222f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11187)

  Close a ZipFile opened with unzOpen. If there is files inside the .Zip opened with unzOpenCurrentFile (see later), these files MUST be closed with unzCloseCurrentFile before call unzClose. return UNZ_OK if there is no problem.

  **Call shape [`unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11187):**

  ```lm2
  archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-696)

  Source: [unzip.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L200) · [unzip.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_b6d41243e73d8c91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11201)

  Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

  **Call shape [`unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11201):**

  ```lm2
  archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-687)

  Source: [unzip.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L683) · [unzip.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_466001e5c810b993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11741)

  **Call shape [`unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11741):**

  ```lm2
  archive\minizip\unzGetOffset(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1954)

  Source: [unzip.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_f620c092b8f55548).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11683)

  Get the current file offset

  **Call shape [`unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11683):**

  ```lm2
  archive\minizip\unzGetOffset64(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1940)

  Source: [unzip.c:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1939) · [unzip.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_696813c9ed34092e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11172)

  **Call shape [`unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11172):**

  ```lm2
  archive\minizip\unzGoToFilePos(input_file input_file_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1233)

  Source: [unzip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0032e1989976e501).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11051)

  **Call shape [`unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11051):**

  ```lm2
  archive\minizip\unzGoToFilePos64(input_file input_file_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1212)

  Source: [unzip.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_84bd2d59413cb3ba).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11713)

  Unzip package allow you browse the directory of the zipfile

  **Call shape [`unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11713):**

  ```lm2
  archive\minizip\unzGoToFirstFile(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1060)

  Source: [unzip.c:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1056) · [unzip.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_d0f4c7de13fd12e0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11719)

  Set the current file of the zipfile to the first file. return UNZ_OK if there is no problem

  **Call shape [`unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11719):**

  ```lm2
  archive\minizip\unzGoToNextFile(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1080)

  Source: [unzip.c:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1075) · [unzip.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_a7d25b7166257f0e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L11023)

  Set the current file of the zipfile to the next file. return UNZ_OK if there is no problem return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

  **Result:** UNZ_OK if the file is found. It becomes the current file.
  UNZ_END_OF_LIST_OF_FILE if the file is not found

  **Call shape [`unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L11023):**

  ```lm2
  archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1112)

  Source: [unzip.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1104) · [unzip.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_66e0e9bcdded63f0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11213)

  **Call shape [`unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11213):**

  ```lm2
  archive\minizip\unzSetOffset(input_file input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1980)

  Source: [unzip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7168f26e441cb5a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10992)

  Set the current file offset

  **Call shape [`unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10992):**

  ```lm2
  archive\minizip\unzSetOffset64(input_file input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1963)

  Source: [unzip.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L433) · [unzip.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_97d995308904cca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10806)

  Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

  **Call shape [`unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10806):**

  ```lm2
  archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-301)

  Source: [unzip.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L292) · [unzip.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7663e78276659375).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L792)

  Returns the compressed size of the current zip entry.

  **Result:** the compressed size in bytes.

  **Upstream usage excerpt:**

  ```c
    zip_entry_close(zip);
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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L792):**

  ```lm2
  archive\kuba_zip\zip_entry_comp_size(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2389)

  Source: [zip.h:353](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L353) · [zip.h:360](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_00c60ebb8e58b467).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_comp_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360)

- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L799)

  Returns byte offset of the current zip entry in the archive's central directory.

  **Result:** the offset in bytes.

  **Call shape [`zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L799):**

  ```lm2
  archive\kuba_zip\zip_entry_dir_offset(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2397)

  Source: [zip.h:371](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L371) · [zip.h:379](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2beb7545f08ce267).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_dir_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)

- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L806)

  Returns the current zip entry's local header file offset in bytes.

  **Result:** the entry's local header file offset in bytes.

  **Call shape [`zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L806):**

  ```lm2
  archive\kuba_zip\zip_entry_header_offset(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2401)

  Source: [zip.h:381](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L381) · [zip.h:388](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2e8ec1f70a1f0c9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_header_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)

- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L770)

  Returns an index of the current zip entry.

  **Result:** the index on success, negative number (< 0) on error.

  **Call shape [`zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L770):**

  ```lm2
  archive\kuba_zip\zip_entry_index(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2334)

  Source: [zip.h:305](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L305) · [zip.h:312](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_a6c3caf17c7afbd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_index](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)

- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L738)

  Determines if the current zip entry is a directory entry.

  **Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
  error.

  **Upstream usage excerpt:**

  ```c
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
  printf("  %s%s\n", name, isdir ? "/" : "");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L738):**

  ```lm2
  archive\kuba_zip\zip_entry_isdir(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2343)

  Source: [zip.h:314](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L314) · [zip.h:322](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_912de4f45cdab70e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_isdir](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322)

- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L745)

  Determines if the current zip entry is a symlink.

  **Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
  error.

  **Call shape [`zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L745):**

  ```lm2
  archive\kuba_zip\zip_entry_issymlink(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2366)

  Source: [zip.h:324](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L324) · [zip.h:332](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_24fc15f4a09683db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_issymlink](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)

- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L720)

  Returns a local name of the current zip entry.

  **Result:** the pointer to the current zip entry name, or NULL on error.

  **Upstream usage excerpt:**

  ```c

  for (i = 0; i < total; i++) {
    if (zip_entry_openbyindex(zip, (size_t)i) != 0)
      continue;

    const char *name = zip_entry_name(zip);
    if (!should_process(name, entries, nentries)) {
      zip_entry_close(zip);
      continue;
    }

    unsigned long long uncomp = zip_entry_size(zip);
    unsigned long long comp = zip_entry_comp_size(zip);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L720):**

  ```lm2
  archive\kuba_zip\zip_entry_name(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2326)

  Source: [zip.h:289](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L289) · [zip.h:303](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_3b5826a9745bb4f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_name](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303)

- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L814)

  Returns the uncompressed size of the current zip entry. Alias for zip_entry_uncomp_size (for backward compatibility).

  **Result:** the uncompressed size in bytes.

  **Upstream usage excerpt:**

  ```c
  if (!should_process(name, entries, nentries)) {
    zip_entry_close(zip);
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
  unsigned int crc = zip_entry_crc32(zip);
  int isdir = zip_entry_isdir(zip);

  size_human(uncomp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  size_human(comp, sbuf, sizeof(sbuf));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L814):**

  ```lm2
  archive\kuba_zip\zip_entry_size(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2381)

  Source: [zip.h:334](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L334) · [zip.h:342](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f65ca532064869ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342)

- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L821)

  Returns the uncompressed size of the current zip entry.

  **Result:** the uncompressed size in bytes.

  **Call shape [`zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L821):**

  ```lm2
  archive\kuba_zip\zip_entry_uncomp_size(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2385)

  Source: [zip.h:344](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L344) · [zip.h:351](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_229c88073ab9303c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_uncomp_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)

- [`archive\zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L642)

  Returns the offset in the stream where the zip header is located.

  **Result:** the return code - 0 if successful, negative number (< 0) on error.

  **Call shape [`zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L642):**

  ```lm2
  archive\kuba_zip\zip_offset(input_zip input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1717)

  Source: [zip.h:228](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L228) · [zip.h:236](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_9d75fc1847b88a41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)

<a id="example-capi_7663e78276659375"></a>
#### Call template: `archive\unzStringFileNameCompare`

Compare Report.xml and report.XML using explicit case-insensitive matching.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: fileName1
        const_char_ptr: fileName2
        int: iCaseSensitivity
        return: int
        run:
            return: archive\unzStringFileNameCompare(fileName1 fileName2 iCaseSensitivity)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `fileName1` | A readable NUL-terminated string Report.xml. |
| `fileName2` | A readable NUL-terminated string report.XML. |
| `iCaseSensitivity` | `2` — Explicit case-insensitive comparison mode; do not use platform-dependent mode zero. |

Conditions of this example:

- Both names are borrowed read-only. The helper does not open a ZIP archive.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L71)

Test execution status: `NOT_RUN`.

<a id="example-capi_f65ca532064869ff"></a>
#### Call template: `archive\zip_entry_size`

Read the uncompressed size of an in-memory ZIP entry containing abc.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @archive\kuba_zip\struct_zip_t: zip
        return: ulonglong
        run:
            return: archive\zip_entry_size(zip)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `zip` | A live read-mode zip_t with the entry sample.txt open; its exact uncompressed bytes are ASCII abc. |

Conditions of this example:

- Build or load an in-memory ZIP fixture with sample.txt containing exactly three bytes; retain the archive and its backing buffer during the query.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L60)

Test execution status: `NOT_RUN`.

### Archive state and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `file`, `zip`, `zipname` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `errnum`, `err`, `mz_err`, `err_num` | An error code used to obtain text or clear state. In gzerror, errnum receives the stream’s last error code. |
| `szComment`, `uSizeBuf`, `buf`, `len` | Storage for a comment or extra field and the permitted write length. |
| `level`, `mode`, `stream`, `zipname`, `password`, `size` | ZIP-stream settings: source, open mode, compression level and password; size specifies the length of an in-memory source. |

- [`archive\gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12326)

  Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending. The advantage to using these instead of gzclose() is that they avoid linking in zlib compression or decompression code that is not used when only reading or only writing respectively. If gzclose() is used, then both compression and decompression code will be included the application when linking to a static zlib library.

  **Call shape [`gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12326):**

  ```lm2
  archive\zlib\gzerror(input_file input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-517)

  Source: [gzlib.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L516) · [zlib.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1774)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_2e5cfd16b44b5c42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8181)

  **Call shape [`mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8181):**

  ```lm2
  archive\microtar\mtar_strerror(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-140)

  Source: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_e87b93434283606d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_strerror](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10291)

  **Call shape [`mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10291):**

  ```lm2
  archive\miniz\mz_zip_clear_last_error(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4704)

  Source: [miniz_zip.h:258](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_099c57af46554ca3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_clear_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)

- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10282)

  **Call shape [`mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10282):**

  ```lm2
  archive\miniz\mz_zip_get_archive_size(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4821)

  Source: [miniz_zip.h:247](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f720f9c2ca0bc019).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_archive_size](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)

- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10339)

  The current max supported size is <= MZ_UINT32_MAX.

  **Call shape [`mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10339):**

  ```lm2
  archive\miniz\mz_zip_get_central_dir_size(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4808)

  Source: [miniz_zip.h:289](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L289) · [miniz_zip.h:290](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_677316e56f9910b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_central_dir_size](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)

- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10329)

  **Call shape [`mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10329):**

  ```lm2
  archive\miniz\mz_zip_get_cfile(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4835)

  Source: [miniz_zip.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3df01b7b32766438).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)

- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L10141)

  **Call shape [`mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L10141):**

  ```lm2
  archive\miniz\mz_zip_get_error_string(input_mz_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4722)

  Source: [miniz_zip.h:260](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6df54e900dd639c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_error_string](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)

- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10296)

  **Call shape [`mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10296):**

  ```lm2
  archive\miniz\mz_zip_get_last_error(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4709)

  Source: [miniz_zip.h:259](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ea8d3f33599b4797).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)

- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10311)

  ------------------- Misc utils

  **Call shape [`mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10311):**

  ```lm2
  archive\miniz\mz_zip_get_mode(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4673)

  Source: [miniz_zip.c:4671](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4671) · [miniz_zip.h:241](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c95dbd979ed5591f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_mode](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)

- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10320)

  **Call shape [`mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10320):**

  ```lm2
  archive\miniz\mz_zip_get_type(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4678)

  Source: [miniz_zip.h:242](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6d359dfce558031b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_get_type](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)

- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L10238)

  A file is considered zip64 if it contained a zip64 end of central directory marker, or if it contained any zip64 extended file information fields in the central directory.

  **Call shape [`mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L10238):**

  ```lm2
  archive\miniz\mz_zip_is_zip64(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4800)

  Source: [miniz_zip.c:4799](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4799) · [miniz_zip.h:285](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fc118c6b35ce121c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_is_zip64](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L286)

- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10301)

  **Call shape [`mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10301):**

  ```lm2
  archive\miniz\mz_zip_peek_last_error(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4696)

  Source: [miniz_zip.h:257](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_e9df8140cd0e9383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_peek_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)

- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9642)

  Note that the m_last_error functionality is not thread safe.

  **Call shape [`mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9642):**

  ```lm2
  archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4683)

  Source: [miniz_zip.h:255](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L255) · [miniz_zip.h:256](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_77f6932b6bb735b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_set_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)

- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11677)

  Addition for GDAL : START

  **Call shape [`unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11677):**

  ```lm2
  archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1524)

  Source: [unzip.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1522) · [unzip.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_fa8be89d24bf47e5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L11039)

  Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

  **Call shape [`unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L11039):**

  ```lm2
  archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1913)

  Source: [unzip.c:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1908) · [unzip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e1c12f37dd13b9a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11228)

  return 1 if the end of file was reached, 0 elsewhere

  **Call shape [`unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11228):**

  ```lm2
  archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1820)

  Source: [unzip.c:1808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1808) · [unzip.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0b2b96eeee1a3952).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11732)

  Give the current position in uncompressed data

  **Call shape [`unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11732):**

  ```lm2
  archive\minizip\unzeof(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1789)

  Source: [unzip.c:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1786) · [unzip.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1ee9a514ffe55428).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unztell`](../../docs/core_catalog/bindings/archive.lm2#L11752)

  Read bytes from the current file (opened by unzOpenCurrentFile) buf contain buffer where data must be copied len the size of buf.

  **Call shape [`unztell`](../../docs/core_catalog/bindings/archive.lm2#L11752):**

  ```lm2
  archive\minizip\unztell(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1756)

  Source: [unzip.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1753) · [unzip.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_77e0ca4e49272a13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11688)

  **Call shape [`unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11688):**

  ```lm2
  archive\minizip\unztell64(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1770)

  Source: [unzip.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_3cab8238d2b9846a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L510)

  Opens zip archive from existing FILE stream with compression level using the given mode. The function additionally returns @param errnum - The stream will not be closed when calling zip_close.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L510):**

  ```lm2
  archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3237)

  Source: [zip.h:662](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L662) · [zip.h:678](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_e02077be556131c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_cstream_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)

- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L763)

  Returns the number of all entries (files and directories) in the zip archive.

  **Result:** the return code - the number of entries on success, negative number
  (< 0) on error.

  **Upstream usage excerpt:**

  ```c
  #endif
  }

  /* Lists archive entries in a tabular format (size, compressed, CRC, name). */
  static int list_archive(struct zip_t *zip, char *const *entries, int nentries) {
    ssize_t total = zip_entries_total(zip);
    ssize_t i;
    unsigned long long total_uncomp = 0, total_comp = 0;
    int count = 0;
    char sbuf[32];

    printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
    printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L763):**

  ```lm2
  archive\kuba_zip\zip_entries_total(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2947)

  Source: [zip.h:505](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L505) · [zip.h:514](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_cafd60720e1ee524).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entries_total](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514)

- [`archive\zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L752)

  Determines if the archive has a zip64 end of central directory headers.

  **Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
  error.

  **Call shape [`zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L752):**

  ```lm2
  archive\kuba_zip\zip_is64(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1708)

  Source: [zip.h:218](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L218) · [zip.h:226](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_530dcb56943e3feb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_is64](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)

- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L370)

  Opens zip archive with a password, additionally returning an error code.

  **Result:** the zip archive handler or NULL on error

  **Upstream usage excerpt:**

  ```c
    usage(argv[0]);
    return 1;
  }

  if (password) {
    zip = zip_open_with_password_and_error(outname, level, mode, password,
                                           &errnum);
  } else {
    zip = zip_openwitherror(outname, level, mode, &errnum);
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
            zip_strerror(errnum));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L370):**

  ```lm2
  archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1594)

  Source: [zip.h:195](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L195) · [zip.h:208](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_4c9bd5bcf68436db).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_open_with_password_and_error](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208)

- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L389)

  Opens zip archive with compression level using the given mode. The function additionally returns @param errnum -

  **Result:** the zip archive handler or NULL on error

  **Upstream usage excerpt:**

  ```c

  if (password) {
    zip = zip_open_with_password_and_error(outname, level, mode, password,
                                           &errnum);
  } else {
    zip = zip_openwitherror(outname, level, mode, &errnum);
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
            zip_strerror(errnum));
    return 1;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L389):**

  ```lm2
  archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1487)

  Source: [zip.h:162](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L162) · [zip.h:177](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_91d8527519970d95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177)

- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L471)

  Opens zip archive stream into memory. The function additionally returns @param errnum -

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L471):**

  ```lm2
  archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3077)

  Source: [zip.h:602](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L602) · [zip.h:619](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_954666ac4401e4b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)

- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L279)

  Looks up the error message string corresponding to an error number.

  **Result:** error message string corresponding to errnum or NULL if error is
  not found.

  **Upstream usage excerpt:**

  ```c
  } else {
    zip = zip_openwitherror(outname, level, mode, &errnum);
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
            zip_strerror(errnum));
    return 1;
  }

  for (i = file_start; i < argc; i++) {
    const char *fname = argv[i];

    if (zip_entry_open(zip, fname) != 0) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L279):**

  ```lm2
  archive\kuba_zip\zip_strerror(input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-355)

  Source: [zip.h:131](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L131) · [zip.h:137](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_28d1d364fc475166).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_strerror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137)

### Extracting and modifying entries

| Arguments | Meaning and use |
| --- | --- |
| `pZip_filename`, `zip`, `db`, `inStream`, `zipname` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `pArchive_name`, `fileIndex` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `pBuf`, `buf_size`, `len`, `size` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `pComment`, `comment_size` | A ZIP comment and extra fields. Each field is supplied with its own length. |
| `arg`, `on_extract`, `on_extract_entry` | A read or extraction callback and the data passed back to that callback by the archive API. |
| `outBuffer`, `outBufferSize`, `offset`, `outSizeProcessed`, `blockIndex` | In SzArEx_Extract, the buffer and its size retain the decompressed block; offset and outSizeProcessed identify the requested file within it. blockIndex allows that block to be reused. |
| `entries`, `len`, `dir` | Entries to delete and their count, or an extraction destination directory and filename. |

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6514)

  SzArEx_Extract extracts file from archive

  **Call shape [`SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6514):**

  ```lm2
  archive\lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zArcIn.c:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1603)

  Source: [7z.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L155) · [7z.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_129fb708ed963e15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8495)

  TODO: Perhaps add an option to leave the existing central dir in place in case the add dies? We could then truncate the file (so the old central dir would be at the end) if something goes wrong.

  **Call shape [`mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8495):**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4525)

  Source: [miniz_zip.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L436) · [miniz_zip.h:437](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_a41c31a5fb0745bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_add_mem_to_archive_file_in_place](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437)

- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8519)

  **Call shape [`mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8519):**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4530)

  Source: [miniz_zip.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_aa4632b7dca09c00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_add_mem_to_archive_file_in_place_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)

- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8536)

  Returns NULL on failure.

  **Call shape [`mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8536):**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4662)

  Source: [miniz_zip.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L443) · [miniz_zip.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_606d07360d716d0f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_extract_archive_file_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)

- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8470)

  **Call shape [`mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8470):**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4623)

  Source: [miniz_zip.h:445](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8e41cdb6c3e1f423).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_extract_archive_file_to_heap_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)

- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L526)

  Deletes zip archive entries.

  **Result:** the number of deleted entries, or negative number (< 0) on error.

  **Call shape [`zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L526):**

  ```lm2
  archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2958)

  Source: [zip.h:518](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L518) · [zip.h:526](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_58c22a1bf46c20dd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entries_delete](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)

- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L672)

  Deletes zip archive entries.

  **Result:** the number of deleted entries, or negative number (< 0) on error.

  **Call shape [`zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L672):**

  ```lm2
  archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2996)

  Source: [zip.h:529](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L529) · [zip.h:537](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_7310ee83d2f9a8a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entries_deletebyindex](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)

- [`archive\zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L313)

  Extracts a zip archive file into directory.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L313):**

  ```lm2
  archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3382)

  Source: [zip.h:706](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L706) · [zip.h:722](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_d77a201e748c0329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)

- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L409)

  Extracts a zip archive stream into directory.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L409):**

  ```lm2
  archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3039)

  Source: [zip.h:545](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L545) · [zip.h:563](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_4fa962875eff8aa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)

### Opening and finalizing archives

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `flags`, `level`, `password` | Entry format and settings: compression method and level, flags, raw/ZIP64 mode and protection settings where supported by the operation. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | An archive source or destination: a path, an open file or an in-memory region with its length. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Allocation reserves and offsets control archive placement. When finalizing a heap archive, ppBuf and pSize receive its buffer and size. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Archive API state and its allocators or file callbacks. Cleanup uses the same set of functions as creation. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5896)

  **Call shape [`SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5896):**

  ```lm2
  archive\lzma_sdk\SzArEx_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [7z.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_045ea1790a6ee0bc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7376)

  **Call shape [`SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7376):**

  ```lm2
  archive\lzma_sdk\SzArEx_Init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [7z.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e593529153a14804).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5885)

  SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

  **Call shape [`SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5885):**

  ```lm2
  archive\lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zArcIn.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1593)

  Source: [7z.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L188) · [7z.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_095cda4e784a1bfd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8329)

  **Call shape [`mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8329):**

  ```lm2
  archive\microtar\mtar_close(input_tar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-211)

  Source: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_cca171f37c2023c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_close](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8334)

  **Call shape [`mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8334):**

  ```lm2
  archive\microtar\mtar_finalize(input_tar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-373)

  Source: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_111876a16fbcacac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_finalize](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

- [`archive\mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8207)

  **Call shape [`mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8207):**

  ```lm2
  archive\microtar\mtar_open(input_tar input_filename input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-177)

  Source: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_0ee291788cf66b28).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_open](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8344)

  **Call shape [`mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8344):**

  ```lm2
  archive\microtar\mtar_rewind(input_tar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-223)

  Source: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_06b4c6c00e0ad7a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_rewind](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

- [`archive\mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8299)

  **Call shape [`mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8299):**

  ```lm2
  archive\microtar\mtar_seek(input_tar input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microtar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-216)

  Source: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_a978d58cd6b21922).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_seek](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L10231)

  Universal end function - calls either mz_zip_reader_end() or mz_zip_writer_end().

  **Call shape [`mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L10231):**

  ```lm2
  archive\miniz\mz_zip_end(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4876)

  Source: [miniz_zip.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L352) · [miniz_zip.h:353](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21edc3a5dfdb25e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)

- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9454)

  Reads n bytes of raw archive data, starting at file offset file_ofs, to pBuf.

  **Call shape [`mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9454):**

  ```lm2
  archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4842)

  Source: [miniz_zip.h:251](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L251) · [miniz_zip.h:252](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cfe6ba38ba6a2fd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_read_archive_data](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)

- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L10245)

  Ends archive reading, freeing all allocations, and closing the input archive file if mz_zip_reader_init_file() was used.

  **Call shape [`mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L10245):**

  ```lm2
  archive\miniz\mz_zip_reader_end(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1012)

  Source: [miniz_zip.h:232](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L232) · [miniz_zip.h:233](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_df964912ef8e0cf4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)

- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9437)

  These functions read and validate the archive's central directory.

  **Call shape [`mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9437):**

  ```lm2
  archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1016)

  Source: [miniz_zip.h:214](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L214) · [miniz_zip.h:215](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_e4c7bf92a2047e04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)

- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9673)

  The FILE will NOT be closed when mz_zip_reader_end() is called.

  **Call shape [`mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9673):**

  ```lm2
  archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1151)

  Source: [miniz_zip.h:228](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L228) · [miniz_zip.h:229](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_7636df47a151009c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)

- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9187)

  actual_archive_size is the true total size of the archive, which may be smaller than the file's actual size on disk. If zero the entire file is treated as the archive.

  **Call shape [`mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9187):**

  ```lm2
  archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1092)

  Source: [miniz_zip.h:222](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L222) · [miniz_zip.h:223](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3d02419a21deb369).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)

- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9235)

  **Call shape [`mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9235):**

  ```lm2
  archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1097)

  Source: [miniz_zip.h:224](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0fa82d35d7c05e01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)

- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9356)

  **Call shape [`mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9356):**

  ```lm2
  archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1044)

  Source: [miniz_zip.h:217](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_292fc6aa020da570).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_init_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)

- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8989)

  Returns -1 if the file cannot be found.

  **Call shape [`mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8989):**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1470)

  Source: [miniz_zip.h:277](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L277) · [miniz_zip.h:278](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_84c7483c28731ef1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_locate_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)

- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9007)

  **Call shape [`mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9007):**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1479)

  Source: [miniz_zip.h:279](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f4f78a04726e62a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_reader_locate_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)

- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10252)

  Note for the archive to be valid, it *must* have been finalized before ending (this function will not do it for you).

  **Call shape [`mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10252):**

  ```lm2
  archive\miniz\mz_zip_writer_end(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4519)

  Source: [miniz_zip.h:428](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L428) · [miniz_zip.h:429](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_20b479f72a9b9e72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)

- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10258)

  An archive must be manually finalized by calling this function for it to be valid.

  **Call shape [`mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10258):**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4406)

  Source: [miniz_zip.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L420) · [miniz_zip.h:421](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_70e24b1555acbb44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_finalize_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)

- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9705)

  The heap block will be allocated using the mz_zip_archive's alloc/realloc callbacks.

  **Call shape [`mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9705):**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4494)

  Source: [miniz_zip.h:424](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L424) · [miniz_zip.h:425](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9aa063607a9573ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_finalize_heap_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)

- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9409)

  The output is streamable, i.e. file_ofs in mz_file_write_func always increases only by n

  **Call shape [`mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9409):**

  ```lm2
  archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2859)

  Source: [miniz_zip.h:361](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L361) · [miniz_zip.h:362](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5d3c30f1d34ec896).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)

- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9656)

  **Call shape [`mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9656):**

  ```lm2
  archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2966)

  Source: [miniz_zip.h:371](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d3f3879afaa98d9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)

- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9201)

  **Call shape [`mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9201):**

  ```lm2
  archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2914)

  Source: [miniz_zip.h:369](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_67c431d4531c4df0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)

- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9217)

  **Call shape [`mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9217):**

  ```lm2
  archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2919)

  Source: [miniz_zip.h:370](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_99d878f08204a54f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)

- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8934)

  the archive is finalized the file's central directory will be hosed.

  **Call shape [`mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8934):**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3075)

  Source: [miniz_zip.h:379](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L379) · [miniz_zip.h:380](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d5809562365996a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_from_reader](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)

- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9158)

  **Call shape [`mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9158):**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2987)

  Source: [miniz_zip.h:381](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f3820213b9243617).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_from_reader_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)

- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9719)

  **Call shape [`mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9719):**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2892)

  Source: [miniz_zip.h:365](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ea7a21b05a1a8db5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)

- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9735)

  **Call shape [`mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9735):**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2864)

  Source: [miniz_zip.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d44c78959e5cd605).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_heap_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)

- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9423)

  **Call shape [`mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9423):**

  ```lm2
  archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2810)

  Source: [miniz_zip.h:363](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_db91236935cc660b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_writer_init_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)

- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10348)

  Important: This must be done before passing the struct to any mz_zip functions.

  **Call shape [`mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10348):**

  ```lm2
  archive\miniz\mz_zip_zero_struct(input_pZip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_zip.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-959)

  Source: [miniz_zip.h:238](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L238) · [miniz_zip.h:239](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0719b95f14a76238).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_zip_zero_struct](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)

- [`archive\unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11699)

  Open a Zip file, like unz64Open, but provide a set of file low level API for read/write the zip file (see ioapi.h)

  **Call shape [`unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11699):**

  ```lm2
  archive\minizip\unzClose(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-668)

  Source: [unzip.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L663) · [unzip.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e62997b436c6391e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10720)

  Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

  **Call shape [`unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10720):**

  ```lm2
  archive\minizip\unzOpen(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-655)

  Source: [unzip.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L157) · [unzip.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7ffb05db4a74ddd6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10852)

  Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip". If the zipfile cannot be opened (file don't exist or in not valid), the return value is NULL. Else, the return value is a unzFile Handle, usable with other function of this unzip package. the "64" function take a const void* pointer, because the path is just the value passed to the open64_file_func callback. Under Windows, if UNICODE is defined, using fill_fopen64_filefunc, the path is a pointer to a wide unicode string (LPCTSTR is LPCWSTR), so const char* does not describe the reality

  **Call shape [`unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10852):**

  ```lm2
  archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-628)

  Source: [unzip.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L169) · [unzip.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_26f05af6945b412b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10909)

  Open a Zip file, like unzOpen, but provide a set of file low level API for read/write the zip file (see ioapi.h)

  **Call shape [`unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10909):**

  ```lm2
  archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-640)

  Source: [unzip.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L187) · [unzip.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0cef6383b6d85974).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10740)

  **Call shape [`unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10740):**

  ```lm2
  archive\minizip\unzOpen64(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [unzip.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-659)

  Source: [unzip.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_df6cfdd7f86c6f30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10789)

  Repair a ZIP file (missing central directory)

  **Call shape [`unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10789):**

  ```lm2
  archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mztools.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=en#line-33)

  Source: [mztools.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L20) · [mztools.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_8eee807b56a7a573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_close`](../../docs/core_catalog/bindings/archive.lm2#L830)

  Closes the zip archive, releases resources - always finalize.

  **Upstream usage excerpt:**

  ```c
  for (i = file_start; i < argc; i++) {
    const char *fname = argv[i];

    if (zip_entry_open(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
      zip_close(zip);
      return 1;
    }
    if (zip_entry_fwrite(zip, fname) != 0) {
      fprintf(stderr, "Error: cannot write '%s'\n", fname);
      zip_entry_close(zip);
      zip_close(zip);
      return 1;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_close`](../../docs/core_catalog/bindings/archive.lm2#L830):**

  ```lm2
  archive\kuba_zip\zip_close(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1685)

  Source: [zip.h:211](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L211) · [zip.h:216](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_8ac385023df4bdf0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216)

- [`archive\zip_create`](../../docs/core_catalog/bindings/archive.lm2#L295)

  Creates a new archive and puts files into a single zip archive.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_create`](../../docs/core_catalog/bindings/archive.lm2#L295):**

  ```lm2
  archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3333)

  Source: [zip.h:690](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L690) · [zip.h:699](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_cd79a07b71af3108).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_create](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)

- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L836)

  Closes the zip archive, releases resources - always finalize. This function is an alias for zip_close function.

  **Call shape [`zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L836):**

  ```lm2
  archive\kuba_zip\zip_cstream_close(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3327)

  Source: [zip.h:680](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L680) · [zip.h:686](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_51d14c89a1023d41).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_cstream_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)

- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L490)

  Opens zip archive from existing FILE stream with compression level using the given mode. The stream will not be closed when calling zip_close.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L490):**

  ```lm2
  archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3232)

  Source: [zip.h:645](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L645) · [zip.h:659](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_605708a1f79615e9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_cstream_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)

- [`archive\zip_open`](../../docs/core_catalog/bindings/archive.lm2#L330)

  Opens zip archive with compression level using the given mode.

  **Result:** the zip archive handler or NULL on error

  **Upstream usage excerpt:**

  ```c
  char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

  if (password) {
    zip = zip_open_with_password(archive, 0, 'r', password);
  } else {
    zip = zip_open(archive, 0, 'r');
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s'\n", archive);
    return 1;
  }

  printf("Archive:  %s\n", archive);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_open`](../../docs/core_catalog/bindings/archive.lm2#L330):**

  ```lm2
  archive\kuba_zip\zip_open(input_zipname input_level input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1482)

  Source: [zip.h:147](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L147) · [zip.h:159](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_04eb4cc70b84b6f0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159)

- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L349)

  Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.

  **Result:** the zip archive handler or NULL on error

  **Upstream usage excerpt:**

  ```c
  int entry_start = positional_start + 1;
  int nentries = argc - entry_start;
  char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

  if (password) {
    zip = zip_open_with_password(archive, 0, 'r', password);
  } else {
    zip = zip_open(archive, 0, 'r');
  }
  if (!zip) {
    fprintf(stderr, "Error: cannot open '%s'\n", archive);
    return 1;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  **Call shape [`zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L349):**

  ```lm2
  archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1587)

  Source: [zip.h:179](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L179) · [zip.h:191](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_91cecfc8b91873e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_open_with_password](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191)

- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L842)

  Close zip archive releases resources.

  **Call shape [`zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L842):**

  ```lm2
  archive\kuba_zip\zip_stream_close(input_zip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3207)

  Source: [zip.h:636](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L636) · [zip.h:643](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_852d4628b1e51572).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)

- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L628)

  Copy zip archive stream output buffer.

  **Result:** copy size

  **Call shape [`zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L628):**

  ```lm2
  archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3176)

  Source: [zip.h:624](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L624) · [zip.h:633](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_3e8e7542a5e49038).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_copy](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)

- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L429)

  Opens zip archive stream into memory.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L429):**

  ```lm2
  archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3059)

  Source: [zip.h:569](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L569) · [zip.h:584](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_6cf5f7a2e65c7a2d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)

- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L449)

  Opens zip archive stream into memory with a password.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L449):**

  ```lm2
  archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3065)

  Source: [zip.h:587](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L587) · [zip.h:599](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f55c5dab39ed07d4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_open_with_password](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)

### Files and byte streams

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len`, `data` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `file`, `p`, `stream` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | The name and open mode select a file; position and origin specify a seek. processedSize reports transferred bytes, while flush controls buffered-write completion. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6993)

  **Call shape [`FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6993):**

  ```lm2
  archive\lzma_sdk\FileInStream_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-423)

  Source: [7zFile.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77) · [7zFile.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1ae921a255d716a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7002)

  **Call shape [`FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7002):**

  ```lm2
  archive\lzma_sdk\FileOutStream_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-440)

  Source: [7zFile.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87) · [7zFile.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e5c38d8c75813511).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7011)

  **Call shape [`FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7011):**

  ```lm2
  archive\lzma_sdk\FileSeqInStream_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-399)

  Source: [7zFile.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67) · [7zFile.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ba03e4c3ec966d20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7386)

  **Call shape [`File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7386):**

  ```lm2
  archive\lzma_sdk\File_Close(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-115)

  Source: [7zFile.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bfcf00c1bb1e0d60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7398)

  ReadFile and WriteFile functions in Windows have BUG: If you Read or Write 64MB or more (probably min_failure_size = 64MB - 32KB + 1) from/to Network file, it returns ERROR_NO_SYSTEM_RESOURCES (Insufficient system resources exist to complete the requested service). Probably in some version of Windows there are problems with other sizes: for 32 MB (maybe also for 16 MB). And message can be "Network connection was lost"

  **Call shape [`File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7398):**

  ```lm2
  archive\lzma_sdk\File_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-40)

  Source: [7zFile.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.c#L26) · [7zFile.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cef4c69fcb86a3ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5955)

  **Call shape [`File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5955):**

  ```lm2
  archive\lzma_sdk\File_GetLength(input_p input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-344)

  Source: [7zFile.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1c281f14de85fefe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5970)

  reads max(*size, remain file's size) bytes

  **Call shape [`File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5970):**

  ```lm2
  archive\lzma_sdk\File_Read(input_p input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-155)

  Source: [7zFile.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L48) · [7zFile.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_88b7ec68c55a7bc7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5943)

  **Call shape [`File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5943):**

  ```lm2
  archive\lzma_sdk\File_Seek(input_p input_pos input_origin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-283)

  Source: [7zFile.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8adcec46ac4d9fed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5929)

  writes *size bytes

  **Call shape [`File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5929):**

  ```lm2
  archive\lzma_sdk\File_Write(input_p input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-221)

  Source: [7zFile.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L51) · [7zFile.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2ac31661116890ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5908)

  **Call shape [`InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5908):**

  ```lm2
  archive\lzma_sdk\InFile_Open(input_p input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-86)

  Source: [7zFile.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9230b9fb3288f6ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5982)

  **Call shape [`InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5982):**

  ```lm2
  archive\lzma_sdk\InFile_OpenW(input_p input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-111)

  Source: [7zFile.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b9e19c1fd3036a0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4729)

  **Call shape [`LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4729):**

  ```lm2
  archive\lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-67)

  Source: [7zTypes.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_601d0a1570807f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4743)

  **Call shape [`LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4743):**

  ```lm2
  archive\lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-91)

  Source: [7zTypes.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5d8f69b62c82dc20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4760)

  reads via ILookInStream::Read

  **Call shape [`LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4760):**

  ```lm2
  archive\lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-77)

  Source: [7zTypes.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L405) · [7zTypes.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_56f634c61f74c9bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4715)

  **Call shape [`LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4715):**

  ```lm2
  archive\lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-61)

  Source: [7zTypes.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_abcac241f253cb48).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5914)

  **Call shape [`OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5914):**

  ```lm2
  archive\lzma_sdk\OutFile_Open(input_p input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-88)

  Source: [7zFile.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bb3fcdeabc8cc937).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5988)

  **Call shape [`OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5988):**

  ```lm2
  archive\lzma_sdk\OutFile_OpenW(input_p input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zFile.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-112)

  Source: [7zFile.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_28118bd0c223b982).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4774)

  SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size); SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType);

  **Call shape [`SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4774):**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-52)

  Source: [7zStream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L30) · [7zTypes.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3af223889aafd1b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4789)

  try to read as much as avail in stream and limited by (*processedSize)

  **Call shape [`SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4789):**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-11)

  Source: [7zStream.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L1) · [7zTypes.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e604efaf8baf89a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12171)

  Return the error message for the last error which occurred on file. If errnum is not NULL, *errnum is set to zlib error number. If an error occurred in the file system and not in the compression library, *errnum is set to Z_ERRNO and the application may consult errno to get the exact error code. The error is reported by gzerror() as soon as it is detected, which may be before all of the data read prior to the error has been returned.

  **Call shape [`gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12171):**

  ```lm2
  archive\zlib\gzclearerr(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-535)

  Source: [gzlib.c:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L534) · [zlib.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1785)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1810fb9c7e729028).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzclose`](../../docs/core_catalog/bindings/archive.lm2#L12111)

  Return true (1) if file is being copied directly while reading, or false (0) if file is a gzip stream being decompressed.

  **Call shape [`gzclose`](../../docs/core_catalog/bindings/archive.lm2#L12111):**

  ```lm2
  archive\zlib\gzclose(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzclose.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=en#line-11)

  Source: [gzclose.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzclose.c#L8) · [zlib.h:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6d54667e67cd07d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L12119)

  Flush all pending output for file, if necessary, close file and deallocate the (de)compression state. Note that once file is closed, you cannot call gzerror with file, since its structures have been deallocated. gzclose must not be called more than once on the same file, just as free must not be called more than once on the same allocation.

  **Call shape [`gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L12119):**

  ```lm2
  archive\zlib\gzclose_r(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-704)

  Source: [gzread.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L703) · [zlib.h:1760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1760)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_79a3d1a6a6c1cc3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L12125)

  -- see zlib.h --

  **Call shape [`gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L12125):**

  ```lm2
  archive\zlib\gzclose_w(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-702)

  Source: [gzwrite.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L701) · [zlib.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1773)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_031f6828d460df24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12140)

  ZEXTERN z_off_t ZEXPORT gzoffset(gzFile file);

  **Call shape [`gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12140):**

  ```lm2
  archive\zlib\gzeof(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-502)

  Source: [gzlib.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L501) · [zlib.h:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_170b26f56b8111e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12277)

  Push c back onto the stream for file to be read as the first character on the next read. At least one character of push-back is always allowed. gzungetc() returns the character pushed, or -1 on failure. gzungetc() will fail if c is -1, and may fail if a character has been pushed but not read yet. If gzungetc is used immediately after gzopen or gzdopen, at least the output buffer size of pushed characters is allowed. (See gzbuffer above.) The pushed character will be discarded if the stream is repositioned with gzseek() or gzrewind().

  **Call shape [`gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12277):**

  ```lm2
  archive\zlib\gzflush(input_file input_flush)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-638)

  Source: [gzwrite.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L637) · [zlib.h:1638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1638)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_39c9b673b8c6afb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12147)

  Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.

  **Call shape [`gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12147):**

  ```lm2
  archive\zlib\gzgetc(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-515)

  Source: [gzread.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L509) · [zlib.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_be5fc5f0501c8383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12153)

  backward compatibility

  **Call shape [`gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12153):**

  ```lm2
  archive\zlib\gzgetc_(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-546)

  Source: [zlib.h:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1971)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d9c28913cbc51c6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzopen`](../../docs/core_catalog/bindings/archive.lm2#L12038)

  -- see zlib.h --

  **Call shape [`gzopen`](../../docs/core_catalog/bindings/archive.lm2#L12038):**

  ```lm2
  archive\zlib\gzopen(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-293)

  Source: [gzlib.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L292) · [zlib.h:2026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2026)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_17cd3a7d21342928).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L12047)

  provide 64-bit offset functions if _LARGEFILE64_SOURCE defined, and/or change the regular functions to 64 bits if _FILE_OFFSET_BITS is 64 (if both are true, the application gets the *64 functions, and the regular functions are changed to 64 bits) -- in case these are set on systems without large file support, _LFS64_LARGEFILE must also be true, except on native Windows, where 64-bit offsets are always available

  **Call shape [`gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L12047):**

  ```lm2
  archive\zlib\gzopen64(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-298)

  Source: [gzlib.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L297) · [zlib.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1981)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_51bf3d064f33db40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12215)

  -- see zlib.h --

  **Call shape [`gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12215):**

  ```lm2
  archive\zlib\gzopen_w(input_path input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-321)

  Source: [gzlib.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L319) · [zlib.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_08c1d54b709ca484).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzprintf`](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082)

  Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types. If the library defines size_t, then z_size_t is identical to size_t. If not, then z_size_t is an unsigned integer type that can contain a pointer.

  **Call form `gzprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [gzwrite.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-513)

  Source: [zlib.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1538) · [zlib.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1556)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12262)

  Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered. If any characters are read or if len is one, the string is terminated with a null character. If no characters are read due to an end-of-file or len is less than one, then the buffer is left untouched.

  **Call shape [`gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12262):**

  ```lm2
  archive\zlib\gzputc(input_file input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-322)

  Source: [gzwrite.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L321) · [zlib.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_3d5b0067bcb615e0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12231)

  Convert, format, compress, and write the arguments (...) to file under control of the string format, as in fprintf. gzprintf returns the number of uncompressed bytes actually written, or a negative zlib error code in case of error. The number of uncompressed bytes written is limited to 8191, or one less than the buffer size given to gzbuffer(). The caller should assure that this limit is not exceeded. If it is exceeded, then gzprintf() will return an error (0) with nothing written.

  **Call shape [`gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12231):**

  ```lm2
  archive\zlib\gzputs(input_file input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-365)

  Source: [gzwrite.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L364) · [zlib.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1560)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_35d590cff62f0579).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzread`](../../docs/core_catalog/bindings/archive.lm2#L12358)

  Dynamically update the compression level and strategy for file. See the description of deflateInit2 for the meaning of these parameters. Previously provided data is flushed before applying the parameter changes.

  **Call shape [`gzread`](../../docs/core_catalog/bindings/archive.lm2#L12358):**

  ```lm2
  archive\zlib\gzread(input_file input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-425)

  Source: [gzread.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L424) · [zlib.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7dbf06d55aafa756).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12406)

  -- see zlib.h --

  **Call shape [`gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12406):**

  ```lm2
  archive\zlib\gzseek(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-442)

  Source: [gzlib.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L441) · [zlib.h:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2027)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_87e00f770687a721).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12391)

  -- see zlib.h --

  **Call shape [`gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12391):**

  ```lm2
  archive\zlib\gzseek64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-372)

  Source: [gzlib.c:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L371) · [zlib.h:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1990)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0b19132193476a02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gztell`](../../docs/core_catalog/bindings/archive.lm2#L12100)

  -- see zlib.h --

  **Call shape [`gztell`](../../docs/core_catalog/bindings/archive.lm2#L12100):**

  ```lm2
  archive\zlib\gztell(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-465)

  Source: [gzlib.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L464) · [zlib.h:2028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_298564dd244a2d0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gztell64`](../../docs/core_catalog/bindings/archive.lm2#L12084)

  -- see zlib.h --

  **Call shape [`gztell64`](../../docs/core_catalog/bindings/archive.lm2#L12084):**

  ```lm2
  archive\zlib\gztell64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-450)

  Source: [gzlib.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L449) · [zlib.h:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1991)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d7b505a2f7facb20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12376)

  Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does. This duplicates the interface of stdio's fread(), with size_t request and return types. If the library defines size_t, then z_size_t is identical to size_t. If not, then z_size_t is an unsigned integer type that can contain a pointer.

  **Call shape [`gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12376):**

  ```lm2
  archive\zlib\gzwrite(input_file input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-270)

  Source: [gzwrite.c:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L269) · [zlib.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_941515acb3004feb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11593)

  Same than zipOpenNewFileInZip4, except versionMadeBy : value for Version made by field flag : value for flag field (compression level info will be added)

  **Call shape [`zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11593):**

  ```lm2
  archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1628)

  Source: [zip.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L308) · [zip.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_47af86519d9a5e47).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

### Buffers and repeated-sequence matching

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | For a match finder, distances receives match lengths and distances, and num specifies positions to skip. In seek operations, offset and origin specify the stream position. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | The PNG helper takes pixels, width, height, channel count and row direction; pLen_out receives the encoded image length. |

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5677)

  **Call shape [`Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5677):**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f66efaa964e1378f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5628)

  **Call shape [`Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5628):**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f5de13fc57269c4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5315)

  **Call shape [`Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5315):**

  ```lm2
  archive\lzma_sdk\Buf_Create(input_p input_size input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-14)

  Source: [7zBuf.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0c38f24d9a2682f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5301)

  **Call shape [`Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5301):**

  ```lm2
  archive\lzma_sdk\Buf_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-31)

  Source: [7zBuf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1b70b6dc7a2d51c0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6916)

  7zBuf.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

  **Call shape [`Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6916):**

  ```lm2
  archive\lzma_sdk\Buf_Init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-8)

  Source: [7zBuf.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.c#L1) · [7zBuf.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_63c5cf29c35b6006).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6954)

  7zBuf2.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

  **Call shape [`DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6954):**

  ```lm2
  archive\lzma_sdk\DynBuf_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-10)

  Source: [7zBuf2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf2.c#L1) · [7zBuf.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c48af674e304c716).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5326)

  **Call shape [`DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5326):**

  ```lm2
  archive\lzma_sdk\DynBuf_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf2.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-46)

  Source: [7zBuf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_80f32b08facb9c83).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6959)

  **Call shape [`DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6959):**

  ```lm2
  archive\lzma_sdk\DynBuf_SeekToBeg(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-17)

  Source: [7zBuf.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_14104f65dd6358ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5342)

  **Call shape [`DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5342):**

  ```lm2
  archive\lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zBuf2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-22)

  Source: [7zBuf.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_98a720ba8fdfaefb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5683)

  **Call shape [`Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5683):**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5d5cb52426b75b50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5634)

  **Call shape [`Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5634):**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3dc5590b434607c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1984)

  Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.

  **Result:** : number of bytes read, 0 at end of file, or an error code (can be tested using LZ4F_isError()).
  A file ending within a frame (truncated) is reported as an error (ERROR_io_read).
  After a decoding error (corrupted data), it keeps returning that error, until a backward LZ4F_seek().

  **Call shape [`LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1984):**

  ```lm2
  archive\lz4\LZ4F_read(input_lz4fRead input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-292)

  Source: [lz4file.h:74](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L74) · [lz4file.h:83](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_be6f4b92f91ba64e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2842)

  Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.

  **Call shape [`LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2842):**

  ```lm2
  archive\lz4\LZ4F_readClose(input_lz4fRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-448)

  Source: [lz4file.h:104](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L104) · [lz4file.h:108](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_67cb41926cdfbb18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2588)

  Opens an LZ4 file for reading. Note that the FILE* handle `fp` must be opened in binary mode.

  **Result:** LZ4F_OK_NoError on success, or error code on failure.
  Can be tested with LZ4F_isError().

  **Call shape [`LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2588):**

  ```lm2
  archive\lz4\LZ4F_readOpen(input_lz4fRead input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-222)

  Source: [lz4file.h:51](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L51) · [lz4file.h:66](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_32e69b164d929bb7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2604)

  v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().

  **Call shape [`LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2604):**

  ```lm2
  archive\lz4\LZ4F_readOpen_advanced(input_lz4fRead input_fp input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-180)

  Source: [lz4file.h:68](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L68) · [lz4file.h:72](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_027bf0813a7a4eb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1965)

  v1.11.0+ Moves the reading position within decoded data, like fseek(). : SEEK_SET (from the beginning) or SEEK_CUR (from current position). SEEK_END is not supported. Seeking forward decodes and discards data up to the requested position. Seeking backward requires the FILE* to be seekable : decoding restarts from the closest preceding resume point, recorded automatically while reading : frame starts, and block starts within frames using independent blocks. Within frames using linked blocks, decoding restarts from the frame start : prefer independent blocks for files meant for random access.

  **Result:** : 0 on success, or an error code (can be tested using LZ4F_isError()).
  Seeking beyond the end of decoded data stops at the end, and returns an error.

  **Call shape [`LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1965):**

  ```lm2
  archive\lz4\LZ4F_seek(input_lz4fRead input_offset input_origin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-397)

  Source: [lz4file.h:85](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L85) · [lz4file.h:97](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_66bf90bcd786c72d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2948)

  v1.11.0+

  **Result:** : current reading position within decoded data.

  **Call shape [`LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2948):**

  ```lm2
  archive\lz4\LZ4F_tell(input_lz4fRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-443)

  Source: [lz4file.h:99](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L99) · [lz4file.h:102](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c34335bc4eeab175).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2275)

  Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.

  **Call shape [`LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2275):**

  ```lm2
  archive\lz4\LZ4F_write(input_lz4fWrite input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-558)

  Source: [lz4file.h:136](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L136) · [lz4file.h:142](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f695ee67bdc6b0ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2895)

  Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.

  **Result:** LZ4F_OK_NoError on success, or error code on failure,
  including one from a previous LZ4F_write() : the frame is then incomplete.
  Resources are released in all cases.

  **Call shape [`LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2895):**

  ```lm2
  archive\lz4\LZ4F_writeClose(input_lz4fWrite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-593)

  Source: [lz4file.h:144](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L144) · [lz4file.h:151](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_ca77e4e57f45a637).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2622)

  Opens an LZ4 file for writing. Note that the FILE* handle `fp` must be opened in write binary mode.

  **Result:** LZ4F_OK_NoError on success, or error code on failure.
  Can be tested with LZ4F_isError().

  **Call shape [`LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2622):**

  ```lm2
  archive\lz4\LZ4F_writeOpen(input_lz4fWrite input_fp input_prefsPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-553)

  Source: [lz4file.h:112](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L112) · [lz4file.h:127](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_9f7c9d1543b4b367).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2640)

  v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().

  **Call shape [`LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2640):**

  ```lm2
  archive\lz4\LZ4F_writeOpen_advanced(input_lz4fWrite input_fp input_prefsPtr input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-497)

  Source: [lz4file.h:129](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L129) · [lz4file.h:133](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_01133ac1c3853fb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5353)

  **Call shape [`LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5353):**

  ```lm2
  archive\lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-167)

  Source: [7zTypes.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423) · [7zTypes.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e185c0c5cb4c4dcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5770)

  void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

  **Call shape [`Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5770):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Ppmd7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L176) · [Ppmd7.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cffad1c5bc3d1803).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7293)

  **Call shape [`Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7293):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Ppmd7.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7a7443e8c6e09c65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7298)

  **Call shape [`Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7298):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Ppmd7.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_dc4661165c5a4a2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7324)

  **Call shape [`SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7324):**

  ```lm2
  archive\lzma_sdk\SecToLook_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-185)

  Source: [7zTypes.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434) · [7zTypes.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c83bc8c5436dd03e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7333)

  **Call shape [`SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7333):**

  ```lm2
  archive\lzma_sdk\SecToRead_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zStream.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-196)

  Source: [7zTypes.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444) · [7zTypes.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6c3761bb2a237aab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4846)

  7zAlloc.h -- Allocation functions 2023-03-04 : Igor Pavlov : Public domain

  **Call shape [`SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4846):**

  ```lm2
  archive\lzma_sdk\SzAlloc(input_p input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zAlloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-38)

  Source: [7zAlloc.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L1) · [7zAlloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_46dd6a691edb7b39).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4834)

  **Call shape [`SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4834):**

  ```lm2
  archive\lzma_sdk\SzAllocTemp(input_p input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zAlloc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-59)

  Source: [7zAlloc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a8513a999a59f4c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4816)

  **Call shape [`SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4816):**

  ```lm2
  archive\lzma_sdk\SzFree(input_p input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zAlloc.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-49)

  Source: [7zAlloc.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0fde5807fe2e6492).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4822)

  **Call shape [`SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4822):**

  ```lm2
  archive\lzma_sdk\SzFreeTemp(input_p input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zAlloc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-75)

  Source: [7zAlloc.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6380116b057a9c7a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L6000)

  **Call shape [`SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L6000):**

  ```lm2
  archive\lzma_sdk\SzGetNextFolderItem(input_f input_sd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [7zArcIn.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-424)

  Source: [7z.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54) · [7z.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b7c78653b4b87f51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11617)

  **Call shape [`fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11617):**

  ```lm2
  archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ioapi.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-222)

  Source: [ioapi.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_f85d4a1843b7361c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11626)

  **Call shape [`fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11626):**

  ```lm2
  archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ioapi.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-211)

  Source: [ioapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_36a8aa57a3417ebf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10979)

  **Call shape [`fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10979):**

  ```lm2
  archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ioapi.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-66)

  Source: [ioapi.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_9bd14a0bfea4b759).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8450)

  strategy may be either MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, or MZ_FIXED

  **Call shape [`tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8450):**

  ```lm2
  archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_tdef.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1462)

  Source: [miniz_tdef.c:1461](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1461) · [miniz_tdef.h:184](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fe101b284fd175d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_create_comp_flags_from_zip_params](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L185)

- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8568)

  **Call shape [`tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8568):**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_tdef.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1573)

  Source: [miniz_tdef.h:73](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8874763e3c9bfeae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_write_image_to_png_file_in_memory](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)

- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8592)

  The caller must mz_free() the returned heap block (which will typically be larger than *pLen_out) when it's no longer needed.

  **Call shape [`tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8592):**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz_tdef.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1490)

  Source: [miniz_tdef.c:1487](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1487) · [miniz_tdef.h:71](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cb266e447308f882).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: tdefl_write_image_to_png_file_in_memory_ex](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L72)

- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11278)

  Return 0 if name is not in the central directory so far, 1 if it is, -1 if the central directory is invalid, -2 if out of memory, or ZIP_PARAMERROR if file is NULL.

  **Call shape [`zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11278):**

  ```lm2
  archive\minizip\zipAlreadyThere(input_file input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-470)

  Source: [zip.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L467) · [zip.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_117b749d313fa3eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11265)

  Close the current file in the zipfile, for file opened with parameter raw=1 in zipOpenNewFileInZip2 uncompressed_size and crc32 are value for the uncompressed size

  **Call shape [`zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11265):**

  ```lm2
  archive\minizip\zipClose(input_file input_global_comment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2107)

  Source: [zip.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L341) · [zip.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_b6ce2a1878178583).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11853)

  Write data in the zipfile

  **Call shape [`zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11853):**

  ```lm2
  archive\minizip\zipCloseFileInZip(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1979)

  Source: [zip.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L318) · [zip.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_ba5531c475088d1b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11608)

  Close the current file in the zipfile

  **Call shape [`zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11608):**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1729)

  Source: [zip.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L323) · [zip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_33523d0cb3332d3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11251)

  **Call shape [`zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11251):**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1733)

  Source: [zip.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_cbfb00ff16015f23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10818)

  **Call shape [`zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10818):**

  ```lm2
  archive\minizip\zipOpen(input_pathname input_append)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1131)

  Source: [zip.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1cd9d54730ac100a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10837)

  Note : there is no delete function into a zipfile. If you want delete file into a zipfile, you must open a zipfile, and create another Of course, you can use RAW reading and writing to copy the file you did not want delete

  **Call shape [`zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10837):**

  ```lm2
  archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1104)

  Source: [zip.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L133) · [zip.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e6d33797337cf63e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10896)

  **Call shape [`zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10896):**

  ```lm2
  archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1115)

  Source: [zip.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_178e1f0e96ece663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10880)

  **Call shape [`zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10880):**

  ```lm2
  archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1030)

  Source: [zip.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_f83ead02103c95db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10864)

  **Call shape [`zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10864):**

  ```lm2
  archive\minizip\zipOpen64(input_pathname input_append)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1135)

  Source: [zip.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_88278fe620d004fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10924)

  Close the zipfile

  **Call shape [`zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10924):**

  ```lm2
  archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zip.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2177)

  Source: [zip.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L349) · [zip.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_23b4d34b529f338e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
