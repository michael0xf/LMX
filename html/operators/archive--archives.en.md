# Archive entries and files

Archive entries and files — the LZ4, LZMA SDK, microtar, miniz, MiniZip, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L279) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3175) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_zlib.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12020) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_lz4.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L968) | Fast lossless block compression. |
| microtar | [Help](../../docs/core_catalog/bindings/systems_microtar.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_microtar.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8113) | A small TAR reader/writer with explicit read, write, seek and close callbacks. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_miniz.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8312) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L10701) | Reading and writing ZIP archives and finding named entries. |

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

- [`archive\mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8161)

  **Call shape [`mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8161):**

  ```lm2
  archive\microtar\mtar_find(input_tar input_name input_h)
  ```

  **C implementation:** [microtar.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-244)

  Source: [microtar.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-71) · [LMX adapter: archive.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8152)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_11a12f4594220cea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:71 (microtar: mtar_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-71) · [LMX adapter: archive.lm2:8152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8152)

- [`archive\mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8279)

  **Call shape [`mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8279):**

  ```lm2
  archive\microtar\mtar_next(input_tar)
  ```

  **C implementation:** [microtar.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-230)

  Source: [microtar.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-70) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_d1ae9b003cb45e02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:70 (microtar: mtar_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-70) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8203)

  **Call shape [`mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8203):**

  ```lm2
  archive\microtar\mtar_read_data(input_tar input_ptr input_size)
  ```

  **C implementation:** [microtar.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-290)

  Source: [microtar.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-73) · [LMX adapter: archive.lm2:8194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8194)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_423c7d59fa1ed388).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:73 (microtar: mtar_read_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-73) · [LMX adapter: archive.lm2:8194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8194)

- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8227)

  **Call shape [`mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8227):**

  ```lm2
  archive\microtar\mtar_read_header(input_tar input_h)
  ```

  **C implementation:** [microtar.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-270)

  Source: [microtar.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-72) · [LMX adapter: archive.lm2:8220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8220)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_77ed8f2eca2347c3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:72 (microtar: mtar_read_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-72) · [LMX adapter: archive.lm2:8220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8220)

- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8189)

  **Call shape [`mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8189):**

  ```lm2
  archive\microtar\mtar_write_data(input_tar input_data input_size)
  ```

  **C implementation:** [microtar.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-357)

  Source: [microtar.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-78) · [LMX adapter: archive.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8180)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_a77791e16179c5fb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:78 (microtar: mtar_write_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-78) · [LMX adapter: archive.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8180)

- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8133)

  **Call shape [`mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8133):**

  ```lm2
  archive\microtar\mtar_write_dir_header(input_tar input_name)
  ```

  **C implementation:** [microtar.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-345)

  Source: [microtar.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-77) · [LMX adapter: archive.lm2:8126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8126)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_5d1c70396ff66794).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:77 (microtar: mtar_write_dir_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-77) · [LMX adapter: archive.lm2:8126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8126)

- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8175)

  **Call shape [`mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8175):**

  ```lm2
  archive\microtar\mtar_write_file_header(input_tar input_name input_size)
  ```

  **C implementation:** [microtar.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-332)

  Source: [microtar.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-76) · [LMX adapter: archive.lm2:8166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_b20585f4eb9815a5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:76 (microtar: mtar_write_file_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-76) · [LMX adapter: archive.lm2:8166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8166)

- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8215)

  **Call shape [`mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8215):**

  ```lm2
  archive\microtar\mtar_write_header(input_tar input_h)
  ```

  **C implementation:** [microtar.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-323)

  Source: [microtar.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-75) · [LMX adapter: archive.lm2:8208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8208)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_6d312216e6c118e2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:75 (microtar: mtar_write_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-75) · [LMX adapter: archive.lm2:8208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8208)

- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9129)

  **Call shape [`mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9129):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
  ```

  **C implementation:** [miniz_zip.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2099)

  Source: [miniz_zip.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-313) · [LMX adapter: archive.lm2:9119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9119)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0a7e6b12cbd734fc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:313 (miniz: mz_zip_reader_extract_file_iter_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-313) · [LMX adapter: archive.lm2:9119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9119)

- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9101)

  **Call shape [`mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9101):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
  ```

  **C implementation:** [miniz_zip.c:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1962)

  Source: [miniz_zip.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-309) · [LMX adapter: archive.lm2:9086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9086)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3c403419bfe8ba2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:309 (miniz: mz_zip_reader_extract_file_to_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-309) · [LMX adapter: archive.lm2:9086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9086)

- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9212)

  **Call shape [`mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9212):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
  ```

  **C implementation:** [miniz_zip.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2333)

  Source: [miniz_zip.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-325) · [LMX adapter: archive.lm2:9200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9200)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_274a0399d14e2618).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:325 (miniz: mz_zip_reader_extract_file_to_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-325) · [LMX adapter: archive.lm2:9200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9200)

- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8916)

  **Call shape [`mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8916):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
  ```

  **C implementation:** [miniz_zip.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2311)

  Source: [miniz_zip.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-321) · [LMX adapter: archive.lm2:8904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8904)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0ba2680377fa30b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:321 (miniz: mz_zip_reader_extract_file_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-321) · [LMX adapter: archive.lm2:8904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8904)

- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9308)

  **Call shape [`mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9308):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
  ```

  **C implementation:** [miniz_zip.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1750)

  Source: [miniz_zip.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-305) · [LMX adapter: archive.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9296)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_256f055ca4bbe4ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:305 (miniz: mz_zip_reader_extract_file_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-305) · [LMX adapter: archive.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9296)

- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9267)

  **Call shape [`mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9267):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1709)

  Source: [miniz_zip.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-299) · [LMX adapter: archive.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9253)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d66a0a92147ec435).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:299 (miniz: mz_zip_reader_extract_file_to_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-299) · [LMX adapter: archive.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9253)

- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9291)

  **Call shape [`mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9291):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  **C implementation:** [miniz_zip.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1696)

  Source: [miniz_zip.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-295) · [LMX adapter: archive.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9272)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8bfd2ca7927e2929).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:295 (miniz: mz_zip_reader_extract_file_to_mem_no_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-295) · [LMX adapter: archive.lm2:9272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9272)

- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10356)

  **Call shape [`mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L10356):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
  ```

  **C implementation:** [miniz_zip.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2228)

  Source: [miniz_zip.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-315) · [LMX adapter: archive.lm2:10350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10350)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1e1886203588749f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:315 (miniz: mz_zip_reader_extract_iter_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-315) · [LMX adapter: archive.lm2:10350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10350)

- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9496)

  Extract a file iteratively

  **Call shape [`mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9496):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
  ```

  **C implementation:** [miniz_zip.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1971)

  Source: [miniz_zip.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-311) · [LMX adapter: archive.lm2:9485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9485) · [miniz_zip.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-312) · [LMX adapter: archive.lm2:9485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9485)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_787cc5e02ce1c355).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:312 (miniz: mz_zip_reader_extract_iter_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-312) · [LMX adapter: archive.lm2:9485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9485)

- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9734)

  **Call shape [`mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L9734):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
  ```

  **C implementation:** [miniz_zip.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2111)

  Source: [miniz_zip.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-314) · [LMX adapter: archive.lm2:9724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9724)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0ea483ef97211220).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:314 (miniz: mz_zip_reader_extract_iter_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-314) · [LMX adapter: archive.lm2:9724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9724)

- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9464)

  Extracts a archive file using a callback function to output the file's data.

  **Call shape [`mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9464):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
  ```

  **C implementation:** [miniz_zip.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1762)

  Source: [miniz_zip.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-307) · [LMX adapter: archive.lm2:9448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9448) · [miniz_zip.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-308) · [LMX adapter: archive.lm2:9448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9448)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_a70757ed9760c2f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:308 (miniz: mz_zip_reader_extract_to_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-308) · [LMX adapter: archive.lm2:9448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9448)

- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9514)

  Extracts a archive file starting at the current position in the destination FILE stream.

  **Call shape [`mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9514):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
  ```

  **C implementation:** [miniz_zip.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2320)

  Source: [miniz_zip.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-323) · [LMX adapter: archive.lm2:9501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9501) · [miniz_zip.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-324) · [LMX adapter: archive.lm2:9501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9501)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c50dc4a3c9cd1dc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:324 (miniz: mz_zip_reader_extract_to_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-324) · [LMX adapter: archive.lm2:9501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9501)

- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9443)

  This function only extracts files, not archive directory records.

  **Call shape [`mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9443):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
  ```

  **C implementation:** [miniz_zip.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2277)

  Source: [miniz_zip.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-319) · [LMX adapter: archive.lm2:9430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9430) · [miniz_zip.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-320) · [LMX adapter: archive.lm2:9430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9430)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1ef9142980cb1ef6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:320 (miniz: mz_zip_reader_extract_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-320) · [LMX adapter: archive.lm2:9430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9430)

- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9611)

  Returns NULL and sets the last error on failure.

  **Call shape [`mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9611):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
  ```

  **C implementation:** [miniz_zip.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1714)

  Source: [miniz_zip.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-303) · [LMX adapter: archive.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9598) · [miniz_zip.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-304) · [LMX adapter: archive.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9598)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b6d82fc62d83f0ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:304 (miniz: mz_zip_reader_extract_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-304) · [LMX adapter: archive.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9598)

- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9534)

  Extracts a archive file to a memory buffer.

  **Call shape [`mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9534):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1704)

  Source: [miniz_zip.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-297) · [LMX adapter: archive.lm2:9519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9519) · [miniz_zip.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-298) · [LMX adapter: archive.lm2:9519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9519)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5f7cff571d993140).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:298 (miniz: mz_zip_reader_extract_to_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-298) · [LMX adapter: archive.lm2:9519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9519)

- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9559)

  There must be at least enough room on the stack to store the inflator's state (~34KB or so).

  **Call shape [`mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9559):**

  ```lm2
  archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
  ```

  **C implementation:** [miniz_zip.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1691)

  Source: [miniz_zip.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-293) · [LMX adapter: archive.lm2:9539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9539) · [miniz_zip.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-294) · [LMX adapter: archive.lm2:9539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9539)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4557f8f117573eef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:294 (miniz: mz_zip_reader_extract_to_mem_no_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-294) · [LMX adapter: archive.lm2:9539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9539)

- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9248)

  Like mz_zip_writer_add_file(), except the file data is read from the specified FILE stream.

  **Call shape [`mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9248):**

  ```lm2
  archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **C implementation:** [miniz_zip.c:3925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3925)

  Source: [miniz_zip.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-408) · [LMX adapter: archive.lm2:9217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9217) · [miniz_zip.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-409) · [LMX adapter: archive.lm2:9217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9217)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4b395dcb01a81447).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:409 (miniz: mz_zip_writer_add_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-409) · [LMX adapter: archive.lm2:9217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9217)

- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8899)

  level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

  **Call shape [`mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8899):**

  ```lm2
  archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
  ```

  **C implementation:** [miniz_zip.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3932)

  Source: [miniz_zip.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-405) · [LMX adapter: archive.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8879) · [miniz_zip.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-406) · [LMX adapter: archive.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8879)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9c7988bc4af24edd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:406 (miniz: mz_zip_writer_add_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-406) · [LMX adapter: archive.lm2:8879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8879)

- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9674)

  This function fully clones the source file's compressed data (no recompression), along with its full filename, extra data (it may add or modify the zip64 local header extra data field), and the optional descriptor following the compressed data.

  **Call shape [`mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9674):**

  ```lm2
  archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  TODO: This func is now pretty freakin complex due to zip64, split it up?

  </details>

  **C implementation:** [miniz_zip.c:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4044)

  Source: [miniz_zip.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4043) · [miniz_zip.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-415) · [LMX adapter: archive.lm2:9662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9662)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f8f87816cfd0bfa6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:416 (miniz: mz_zip_writer_add_from_zip_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-416) · [LMX adapter: archive.lm2:9662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9662)

- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L9042)

  level_and_flags - compression level (0-10, see MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) logically OR'd with zero or more mz_zip_flags, or just set to MZ_DEFAULT_COMPRESSION.

  **Call shape [`mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L9042):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  TODO: pArchive_name is a terrible name here!

  </details>

  **C implementation:** [miniz_zip.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3081)

  Source: [miniz_zip.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3080) · [miniz_zip.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-385) · [LMX adapter: archive.lm2:9025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9025)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ad54bcfb5a8e1925).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:386 (miniz: mz_zip_writer_add_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-386) · [LMX adapter: archive.lm2:9025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9025)

  <a id="scenario-miniz-memory-zip"></a>
  **Write and read a named ZIP entry in memory**

  Create an in-memory ZIP and add config.txt containing “mode=offline”. Open the finished archive for reading and locate the entry by name.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  MinizMemoryZip:
      return: int
      run:
          []char: payload := "mode=offline"
          []char: entryName := "config.txt\0"
          []char: missingName := "missing.txt\0"
          archive\miniz\mz_zip_archive: writer
          archive\miniz\mz_zip_archive: reader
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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.lm3&lang=en&ref=main#line-1)

- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8980)

  uncomp_size/uncomp_crc32 are only used if the MZ_ZIP_FLAG_COMPRESSED_DATA flag is specified.

  **Call shape [`mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8980):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
  ```

  **C implementation:** [miniz_zip.c:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3260)

  Source: [miniz_zip.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-389) · [LMX adapter: archive.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8955) · [miniz_zip.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-390) · [LMX adapter: archive.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8955)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ef1b429c0f61b7f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:390 (miniz: mz_zip_writer_add_mem_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-390) · [LMX adapter: archive.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8955)

- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L9020)

  **Call shape [`mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L9020):**

  ```lm2
  archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **C implementation:** [miniz_zip.c:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3266)

  Source: [miniz_zip.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-393) · [LMX adapter: archive.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8985)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c56c3269c554a3e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:393 (miniz: mz_zip_writer_add_mem_ex_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-393) · [LMX adapter: archive.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8985)

- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9081)

  File data is supplied via a read callback function. User mz_zip_writer_add_(c)file to add a file directly.

  **Call shape [`mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L9081):**

  ```lm2
  archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
  ```

  **C implementation:** [miniz_zip.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3552)

  Source: [miniz_zip.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-398) · [LMX adapter: archive.lm2:9047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9047) · [miniz_zip.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-399) · [LMX adapter: archive.lm2:9047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9047)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_dc9aa06dd54011f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:399 (miniz: mz_zip_writer_add_read_buf_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-399) · [LMX adapter: archive.lm2:9047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9047)

- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11710)

  Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

  **Call shape [`unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11710):**

  ```lm2
  archive\minizip\unzCloseCurrentFile(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Close the file in zip opened with unzOpenCurrentFile
  Return UNZ_CRCERROR if all the file was read but the CRC is not good

  </details>

  **C implementation:** [unzip.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1867)

  Source: [unzip.c:1863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1863) · [unzip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-369) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_060bf366faa7d41b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11729)

  for reading the content of the current zipfile, you can open it, read data from it, and close it (you can close it before reading all the file)

  **Call shape [`unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11729):**

  ```lm2
  archive\minizip\unzOpenCurrentFile(input_file)
  ```

  **C implementation:** [unzip.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1510)

  Source: [unzip.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-333) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695) · [unzip.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-337) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_92019bb2d44087d9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L11054)

  Open for reading data the current file in the zipfile. password is a crypting password If there is no error, the return value is UNZ_OK.

  **Call shape [`unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L11054):**

  ```lm2
  archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
  ```

  **C implementation:** [unzip.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1518)

  Source: [unzip.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-345) · [LMX adapter: archive.lm2:11041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11041) · [unzip.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-351) · [LMX adapter: archive.lm2:11041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11041)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_4bb39c54ace803a6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L11075)

  Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

  **Call shape [`unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L11075):**

  ```lm2
  archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open for reading data the current file in the zipfile.
  If there is no error and the file is opened, the return value is UNZ_OK.

  </details>

  **C implementation:** [unzip.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1340)

  Source: [unzip.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1336) · [unzip.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-355) · [LMX adapter: archive.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11059)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_783ed20d27140428).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L10989)

  Open for reading data the current file in the zipfile. If there is no error, the return value is UNZ_OK.

  **Call shape [`unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L10989):**

  ```lm2
  archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
  ```

  **C implementation:** [unzip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1514)

  Source: [unzip.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-338) · [LMX adapter: archive.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10981) · [unzip.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-343) · [LMX adapter: archive.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10981)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_ef97593434351b20).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11226)

  Close the file in zip opened with unzOpenCurrentFile Return UNZ_CRCERROR if all the file was read but the CRC is not good

  **Call shape [`unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11226):**

  ```lm2
  archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read bytes from the current file.
  buf contain buffer where data must be copied
  len the size of buf.

  return the number of byte copied if some bytes are copied
  return 0 if the end of file was reached
  return <0 with error code if there is an error
  (UNZ_ERRNO for IO error, or zLib error for uncompress error)

  </details>

  **C implementation:** [unzip.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1549)

  Source: [unzip.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1539) · [unzip.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-380) · [LMX adapter: archive.lm2:11207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11207)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_09af489c1808d665).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11533)

  **Call shape [`zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11533):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
  ```

  **C implementation:** [zip.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1578)

  Source: [zip.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-153) · [LMX adapter: archive.lm2:11510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11510)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7a03b01b20c55bee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

  <a id="scenario-more_data_minizip_entry"></a>
  **Write ZIP with classic MiniZip**

  Create a compressed value.txt entry containing 42 and read it through the unz interface. Archive writing and current-entry reading use distinct handle types.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/xlsxio_minizip.lm2"

  MinizipEntry:
      return: int
      run:
          archive\minizip\zipFile: writer := archive\zipOpen("value.zip", MinizipNative\APPEND_STATUS_CREATE())
          [3]char: text
          Standard\memset(@text[0], 0, 3)
          Standard\assert(writer != 0)
          Standard\assert(archive\zipOpenNewFileInZip(writer, "value.txt", 0, 0, 0, 0, 0, 0, MinizipNative\Z_DEFLATED(), 6) = MinizipNative\ZIP_OK())
          Standard\assert(archive\zipWriteInFileInZip(writer, "42", 2) = MinizipNative\ZIP_OK())
          Standard\assert(archive\zipCloseFileInZip(writer) = MinizipNative\ZIP_OK() && archive\zipClose(writer, 0) = MinizipNative\ZIP_OK())
          archive\minizip\unzFile: reader := archive\unzOpen("value.zip")
          Standard\assert(reader != 0)
          Standard\assert(archive\unzLocateFile(reader, "value.txt", 1) = MinizipNative\UNZ_OK() && archive\unzOpenCurrentFile(reader) = MinizipNative\UNZ_OK())
          Standard\assert(archive\unzReadCurrentFile(reader, @text[0], 2) = 2 && Standard\strcmp(@text[0], "42") = 0)
          Standard\assert(archive\unzReadCurrentFile(reader, @text[2], 1) = 0)
          Standard\assert(archive\unzCloseCurrentFile(reader) = MinizipNative\UNZ_OK() && archive\unzClose(reader) = MinizipNative\UNZ_OK())
          Standard\assert(Standard\remove("value.zip") = 0)
          Standard\puts("MiniZip value.txt: 42; checksum valid")
          return: 0
  ```

  Verify the two bytes 42 and the entry’s end of data. Closing the current entry also checks its checksum; then close the archive and delete the file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.lm3&lang=en&ref=main#line-1)

- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11424)

  Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

  **Call shape [`zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11424):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

  </details>

  **C implementation:** [zip.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1542)

  Source: [zip.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-176) · [LMX adapter: archive.lm2:11395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11395) · [zip.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-198) · [LMX adapter: archive.lm2:11395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11395)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_84de1cc0699c54b6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11390)

  **Call shape [`zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11390):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
  ```

  **C implementation:** [zip.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1554)

  Source: [zip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-211) · [LMX adapter: archive.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_5075e2554c4099b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11311)

  Same than zipOpenNewFileInZip, except if raw=1, we write raw file

  **Call shape [`zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11311):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
  ```

  **C implementation:** [zip.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1514)

  Source: [zip.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-223) · [LMX adapter: archive.lm2:11273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11273) · [zip.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-227) · [LMX adapter: archive.lm2:11273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11273)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0a60ca66d565f827).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11578)

  **Call shape [`zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11578):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
  ```

  **C implementation:** [zip.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1528)

  Source: [zip.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-244) · [LMX adapter: archive.lm2:11538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11538)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7534e31f1393b419).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11357)

  Same than zipOpenNewFileInZip2, except windowBits,memLevel,,strategy : see parameter strategy in deflateInit2

  **Call shape [`zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11357):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
  ```

  **C implementation:** [zip.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1499)

  Source: [zip.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-262) · [LMX adapter: archive.lm2:11316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11316) · [zip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-269) · [LMX adapter: archive.lm2:11316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11316)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1a19b90f198dc304).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11505)

  NOTE. When writing RAW the ZIP64 extended information in extrafield_local and extrafield_global needs to be stripped before calling this function it can be done with zipRemoveExtraInfoBlock

  **Call shape [`zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11505):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is not done here because then we need to realloc a new buffer since parameters are 'const' and I want to minimize
  unnecessary allocations.

  </details>

  **C implementation:** [zip.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1275)

  Source: [zip.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1267) · [zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-289) · [LMX adapter: archive.lm2:11459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11459)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_3ef6beb11dd92c2a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11454)

  **Call shape [`zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11454):**

  ```lm2
  archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
  ```

  **C implementation:** [zip.c:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1566)

  Source: [zip.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-164) · [LMX adapter: archive.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11428)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_780c5fa16b887faa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L741)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L741):**

  ```lm2
  archive\kuba_zip\zip_entry_close(input_zip)
  ```

  <a id="worked-capi_a9d9a36d16d6e7df"></a>
  **LMX example · `zip_entry_close`**

  Check whether `zip_entry_close` succeeded.

  ```lm2
  int: status := archive\kuba_zip\zip_entry_close(zip)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [zip.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2098)

  Source: [zip.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-280) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-287) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_a9d9a36d16d6e7df).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:287 (kuba_zip: zip_entry_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-287) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L718)

  Extracts the current zip entry using a callback function (on_extract).

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L718):**

  ```lm2
  archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
  ```

  **C implementation:** [zip.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2906)

  Source: [zip.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-487) · [LMX adapter: archive.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-706) · [zip.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-498) · [LMX adapter: archive.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-706)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2c6db1713f7cb10c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:498 (kuba_zip: zip_entry_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-498) · [LMX adapter: archive.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-706)

- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L571)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L571):**

  ```lm2
  archive\kuba_zip\zip_entry_fread(input_zip input_filename)
  ```

  **C implementation:** [zip.c:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2837)

  Source: [zip.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-477) · [LMX adapter: archive.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562) · [zip.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-485) · [LMX adapter: archive.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_a5c7a6280c53f37b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:485 (kuba_zip: zip_entry_fread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-485) · [LMX adapter: archive.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562)

- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L579)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L579):**

  ```lm2
  archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
  ```

  **C implementation:** [zip.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2461)

  Source: [zip.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-404) · [LMX adapter: archive.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562) · [zip.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-412) · [LMX adapter: archive.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_53802a76bc6d0a84).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:412 (kuba_zip: zip_entry_fwrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-412) · [LMX adapter: archive.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562)

- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L612)

  Extracts the current zip entry into a memory buffer using no memory allocation.

  **Result:** the return code - the number of bytes actually read on success.
  Otherwise a negative number (< 0) on error (e.g. bufsize is not
  large enough).

  **Call shape [`zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L612):**

  ```lm2
  archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: ensure supplied output buffer is large enough.
  zip_entry_size function (returns uncompressed size for the current
  entry) can be handy to estimate how big buffer is needed.
  For large entries, please take a look at zip_entry_extract function.

  </details>

  **C implementation:** [zip.c:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2713)

  Source: [zip.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-436) · [LMX adapter: archive.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-600) · [zip.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-453) · [LMX adapter: archive.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-600)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2f6646e260c16e97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:453 (kuba_zip: zip_entry_noallocread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-453) · [LMX adapter: archive.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-600)

- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L701)

  Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.

  **Result:** the return code - the number of bytes actually read on success.
  Otherwise a negative number (< 0) on error (e.g. offset is too
  large).

  **Call shape [`zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L701):**

  ```lm2
  archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: the iterator api uses an allocation to create its state
  note: each call will iterate from the start of the entry

  </details>

  **C implementation:** [zip.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2758)

  Source: [zip.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-456) · [LMX adapter: archive.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-687) · [zip.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-472) · [LMX adapter: archive.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-687)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_365c13157eb57695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:472 (kuba_zip: zip_entry_noallocreadwithoffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-472) · [LMX adapter: archive.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-687)

- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L550)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L550):**

  ```lm2
  archive\kuba_zip\zip_entry_open(input_zip input_entryname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For zip archive opened in 'w' or 'a' mode the function will append
  a new entry. In readonly mode the function tries to locate the entry
  in global dictionary.

  </details>

  **C implementation:** [zip.c:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2011)

  Source: [zip.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-238) · [LMX adapter: archive.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541) · [zip.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-250) · [LMX adapter: archive.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_6b944e7fb95e80e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:250 (kuba_zip: zip_entry_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-250) · [LMX adapter: archive.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)

- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L666)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L666):**

  ```lm2
  archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is only valid if zip archive was opened in 'r' (readonly)
  mode.

  </details>

  **C implementation:** [zip.c:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2019)

  Source: [zip.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-267) · [LMX adapter: archive.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-657) · [zip.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-278) · [LMX adapter: archive.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-657)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2395e31527190e2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:278 (kuba_zip: zip_entry_openbyindex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-278) · [LMX adapter: archive.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-657)

- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L558)

  Opens an entry by name in the zip archive.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L558):**

  ```lm2
  archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For zip archive opened in 'w' or 'a' mode the function will append
  a new entry. In readonly mode the function tries to locate the entry
  in global dictionary (case sensitive).

  </details>

  **C implementation:** [zip.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2015)

  Source: [zip.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-252) · [LMX adapter: archive.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541) · [zip.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-264) · [LMX adapter: archive.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_b9101252565df1f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:264 (kuba_zip: zip_entry_opencasesensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-264) · [LMX adapter: archive.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)

- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L629)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L629):**

  ```lm2
  archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates sufficient memory for a output buffer.

  note: remember to release memory allocated for a output buffer.
  for large entries, please take a look at zip_entry_extract function.

  </details>

  **C implementation:** [zip.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2679)

  Source: [zip.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-418) · [LMX adapter: archive.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617) · [zip.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-433) · [LMX adapter: archive.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_4f17861b68c605b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:433 (kuba_zip: zip_entry_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-433) · [LMX adapter: archive.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)

- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L595)

  Compresses an input buffer for the current zip entry.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L595):**

  ```lm2
  archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
  ```

  **C implementation:** [zip.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2407)

  Source: [zip.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-392) · [LMX adapter: archive.lm2:584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-584) · [zip.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-401) · [LMX adapter: archive.lm2:584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-584)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_7a31ad0555924465).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:401 (kuba_zip: zip_entry_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-401) · [LMX adapter: archive.lm2:584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-584)

  <a id="scenario-more_data_kuba_zip_entry"></a>
  **Store a named file in ZIP**

  Create a ZIP containing one notes.txt entry, then reopen it for reading. An entry name locates its content without extracting other files.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"

  KubaZipEntry:
      return: int
      run:
          @archive\kuba_zip\struct_zip_t: zipArchive := archive\zip_open("notes.zip", 6, 'w')
          [6]char: text
          Standard\memset(@text[0], 0, 6)
          Standard\assert(zipArchive != 0)
          Standard\assert(archive\zip_entry_open(zipArchive, "notes.txt") = 0)
          Standard\assert(archive\zip_entry_write(zipArchive, "hello", 5) = 0)
          Standard\assert(archive\zip_entry_close(zipArchive) = 0)
          archive\zip_close(zipArchive)
          zipArchive := archive\zip_open("notes.zip", 0, 'r')
          Standard\assert(zipArchive != 0 && archive\zip_entry_open(zipArchive, "notes.txt") = 0)
          Standard\assert(archive\zip_entry_size(zipArchive) = 5)
          Standard\assert(archive\zip_entry_noallocread(zipArchive, @text[0], 5) = 5 && Standard\strcmp(@text[0], "hello") = 0)
          Standard\assert(archive\zip_entry_close(zipArchive) = 0)
          archive\zip_close(zipArchive)
          Standard\assert(Standard\remove("notes.zip") = 0)
          Standard\puts("ZIP notes.txt: hello")
          return: 0
  ```

  The entry contains five bytes and reads back as hello. Close the entry before the archive and remove the temporary ZIP after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.lm3&lang=en&ref=main#line-1)

<a id="example-capi_77ed8f2eca2347c3"></a>
#### LMX example · `mtar_read_header`

Read a TAR header from a block of 512 zero bytes. Supply storage for the header.

```lm2
EndOfArchive:
    @archive\microtar\mtar_t: archiveFile
    @archive\microtar\mtar_header_t: header
    return: int
    run:
        return: archive\microtar\mtar_read_header(archiveFile header)
```

Code −7 marks the normal end of the archive. Do not interpret the output header as a file entry in this case.

[`mtar_read_header`](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_77ed8f2eca2347c3) · [Reference inputs](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/systems_microtar.help.lm2#L66)

**Practical examples**

- [Write and locate a named TAR member](../../docs/core_catalog/bindings/help/systems_microtar.md#scenario-more_systems_tar_member)

### Entry names, sizes and lookup

| Arguments | Meaning and use |
| --- | --- |
| `file`, `zip`, `pZip` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `file_index`, `pFilename`, `fileIndex` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `pMem`, `size` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `szFileName`, `pfile_info`, `pglobal_info`, `fileNameBufferSize`, `szComment`, `commentBufferSize`, `pStat` | Entry or archive headers and metadata. Get operations receive result storage; text-buffer capacity bounds the written name or comment. |
| `file_pos`, `pos`, `folderIndex`, `offset`, `indexInFolder` | A saved position or index in the archive structure, used to revisit an entry or locate its contents. |

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6448)

  if dest == NULL, the return value specifies the required size of the buffer, in 16-bit characters, including the null-terminating character. if dest != NULL, the return value specifies the number of 16-bit characters that are written to the dest, including the null-terminating character.

  **Call shape [`SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L6448):**

  ```lm2
  archive\lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
  ```

  **C implementation:** [7zArcIn.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1680)

  Source: [7z.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-140) · [LMX adapter: archive.lm2:6435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6435) · [7z.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-146) · [LMX adapter: archive.lm2:6435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6435)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7915902e2274ebd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee)

  **Call form `SzArEx_GetFolderFullPackSize`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [7z.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-138) · [LMX description: archives_lzma_sdk.lmx:452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_891e9f66a39807ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc)

  **Call form `SzArEx_GetFolderStreamPos`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [7z.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-137) · [LMX description: archives_lzma_sdk.lmx:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_lzma_sdk.lmx&lang=en#line-453)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_402528a16b0f02bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10274)

  **Call shape [`mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L10274):**

  ```lm2
  archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4828)

  Source: [miniz_zip.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-248) · [LMX adapter: archive.lm2:10269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10269)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ac5ab639c45b18fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:248 (miniz: mz_zip_get_archive_file_start_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-248) · [LMX adapter: archive.lm2:10269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10269)

- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9593)

  Returns detailed information about an archive file entry.

  **Call shape [`mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9593):**

  ```lm2
  archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
  ```

  **C implementation:** [miniz_zip.c:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4871)

  Source: [miniz_zip.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-281) · [LMX adapter: archive.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9582) · [miniz_zip.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-282) · [LMX adapter: archive.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9582)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4eb6730c2964e017).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:282 (miniz: mz_zip_reader_file_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-282) · [LMX adapter: archive.lm2:9582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9582)

- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9577)

  Returns the number of bytes written to pFilename, or if filename_buf_size is 0 this function returns the number of bytes needed to fully store the filename.

  **Call shape [`mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9577):**

  ```lm2
  archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
  ```

  **C implementation:** [miniz_zip.c:4850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4850)

  Source: [miniz_zip.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-272) · [LMX adapter: archive.lm2:9564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9564) · [miniz_zip.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-273) · [LMX adapter: archive.lm2:9564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9564)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_50d8d4d64180a519).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:273 (miniz: mz_zip_reader_get_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-273) · [LMX adapter: archive.lm2:9564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9564)

- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10265)

  Returns the total number of files in the archive.

  **Call shape [`mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L10265):**

  ```lm2
  archive\miniz\mz_zip_reader_get_num_files(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4816)

  Source: [miniz_zip.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-244) · [LMX adapter: archive.lm2:10259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10259) · [miniz_zip.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-245) · [LMX adapter: archive.lm2:10259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10259)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_e7b8bf4625e1259b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:245 (miniz: mz_zip_reader_get_num_files)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-245) · [LMX adapter: archive.lm2:10259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10259)

- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9338)

  MZ_TRUE if the archive file entry is a directory entry.

  **Call shape [`mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9338):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
  ```

  **C implementation:** [miniz_zip.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1250)

  Source: [miniz_zip.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-262) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330) · [miniz_zip.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-263) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_32cb31bb1efc3d54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:263 (miniz: mz_zip_reader_is_file_a_directory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-263) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330)

- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9345)

  MZ_TRUE if the file is encrypted/strong encrypted.

  **Call shape [`mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9345):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
  ```

  **C implementation:** [miniz_zip.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1200)

  Source: [miniz_zip.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-265) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330) · [miniz_zip.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-266) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_68da552852528ac2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:266 (miniz: mz_zip_reader_is_file_encrypted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-266) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330)

- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9353)

  MZ_TRUE if the compression method is supported, and the file is not encrypted, and the file is not a compressed patch file.

  **Call shape [`mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9353):**

  ```lm2
  archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
  ```

  **C implementation:** [miniz_zip.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1214)

  Source: [miniz_zip.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-268) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330) · [miniz_zip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-269) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cb8be476965a67ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:269 (miniz: mz_zip_reader_is_file_supported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-269) · [LMX adapter: archive.lm2:9330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9330)

- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9366)

  Validates an entire archive by calling mz_zip_validate_file() on each file.

  **Call shape [`mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9366):**

  ```lm2
  archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
  ```

  **C implementation:** [miniz_zip.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2566)

  Source: [miniz_zip.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-343) · [LMX adapter: archive.lm2:9357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9357) · [miniz_zip.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-344) · [LMX adapter: archive.lm2:9357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9357)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f8fbc6c1d3c1e544).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:344 (miniz: mz_zip_validate_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-344) · [LMX adapter: archive.lm2:9357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9357)

- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9481)

  It also validates that each file can be successfully uncompressed unless the MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY is specified.

  **Call shape [`mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9481):**

  ```lm2
  archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
  ```

  **C implementation:** [miniz_zip.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2351)

  Source: [miniz_zip.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-340) · [LMX adapter: archive.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9469) · [miniz_zip.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-341) · [LMX adapter: archive.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9469)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_40fd7c8600304036).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:341 (miniz: mz_zip_validate_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-341) · [LMX adapter: archive.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9469)

- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8470)

  **Call shape [`mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L8470):**

  ```lm2
  archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
  ```

  **C implementation:** [miniz_zip.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2658)

  Source: [miniz_zip.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-349) · [LMX adapter: archive.lm2:8460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8460)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_2b04a0b726419578).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:349 (miniz: mz_zip_validate_file_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-349) · [LMX adapter: archive.lm2:8460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8460)

- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8550)

  Misc utils/helpers, valid for ZIP reading or writing

  **Call shape [`mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L8550):**

  ```lm2
  archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
  ```

  **C implementation:** [miniz_zip.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2616)

  Source: [miniz_zip.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-346) · [LMX adapter: archive.lm2:8537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8537) · [miniz_zip.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-347) · [LMX adapter: archive.lm2:8537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8537)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6149d9992cf253b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:347 (miniz: mz_zip_validate_mem_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-347) · [LMX adapter: archive.lm2:8537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8537)

- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11142)

  **Call shape [`unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11142):**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  **C implementation:** [unzip.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1019)

  Source: [unzip.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-298) · [LMX adapter: archive.lm2:11122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11122)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_658d1495b170d3e4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11117)

  Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

  **Call shape [`unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11117):**

  ```lm2
  archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
  ```

  **C implementation:** [unzip.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1008)

  Source: [unzip.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1003) · [unzip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-289) · [LMX adapter: archive.lm2:11095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11095)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e4570cbb5862b97d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11155)

  **Call shape [`unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11155):**

  ```lm2
  archive\minizip\unzGetFilePos(input_file input_file_pos)
  ```

  **C implementation:** [unzip.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1201)

  Source: [unzip.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-265) · [LMX adapter: archive.lm2:11147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11147)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_33db17ed768f4f15).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11090)

  typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset in file ZPOS64_T num_of_file; // # of file } unz_file_pos;

  **Call shape [`unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11090):**

  ```lm2
  archive\minizip\unzGetFilePos64(input_file input_file_pos)
  ```

  **C implementation:** [unzip.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1186)

  Source: [unzip.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1178) · [unzip.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-279) · [LMX adapter: archive.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11080)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_96ab2e37489b222f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11176)

  Close a ZipFile opened with unzOpen. If there is files inside the .Zip opened with unzOpenCurrentFile (see later), these files MUST be closed with unzCloseCurrentFile before call unzClose. return UNZ_OK if there is no problem.

  **Call shape [`unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11176):**

  ```lm2
  archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
  ```

  **C implementation:** [unzip.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-696)

  Source: [unzip.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-200) · [LMX adapter: archive.lm2:11166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11166) · [unzip.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-206) · [LMX adapter: archive.lm2:11166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11166)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_b6d41243e73d8c91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11190)

  Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

  **Call shape [`unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11190):**

  ```lm2
  archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
  ```

  **C implementation:** [unzip.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-687)

  Source: [unzip.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-683) · [unzip.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-209) · [LMX adapter: archive.lm2:11181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11181)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_466001e5c810b993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11744)

  **Call shape [`unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11744):**

  ```lm2
  archive\minizip\unzGetOffset(input_file)
  ```

  **C implementation:** [unzip.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1954)

  Source: [unzip.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-431) · [LMX adapter: archive.lm2:11739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11739)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_f620c092b8f55548).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11686)

  Get the current file offset

  **Call shape [`unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11686):**

  ```lm2
  archive\minizip\unzGetOffset64(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Additions by RX '2004

  </details>

  **C implementation:** [unzip.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1940)

  Source: [unzip.c:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1939) · [unzip.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-429) · [LMX adapter: archive.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11674)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_696813c9ed34092e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11161)

  **Call shape [`unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L11161):**

  ```lm2
  archive\minizip\unzGoToFilePos(input_file input_file_pos)
  ```

  **C implementation:** [unzip.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1233)

  Source: [unzip.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-269) · [LMX adapter: archive.lm2:11147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11147)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0032e1989976e501).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11036)

  **Call shape [`unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L11036):**

  ```lm2
  archive\minizip\unzGoToFilePos64(input_file input_file_pos)
  ```

  **C implementation:** [unzip.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1212)

  Source: [unzip.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-283) · [LMX adapter: archive.lm2:11029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11029)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_84bd2d59413cb3ba).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11716)

  Unzip package allow you browse the directory of the zipfile

  **Call shape [`unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11716):**

  ```lm2
  archive\minizip\unzGoToFirstFile(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the current file of the zipfile to the first file.
  return UNZ_OK if there is no problem

  </details>

  **C implementation:** [unzip.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1060)

  Source: [unzip.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1056) · [unzip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-228) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_d0f4c7de13fd12e0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11722)

  Set the current file of the zipfile to the first file. return UNZ_OK if there is no problem

  **Call shape [`unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11722):**

  ```lm2
  archive\minizip\unzGoToNextFile(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the current file of the zipfile to the next file.
  return UNZ_OK if there is no problem
  return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

  </details>

  **C implementation:** [unzip.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1080)

  Source: [unzip.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1075) · [unzip.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-231) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_a7d25b7166257f0e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L11008)

  Set the current file of the zipfile to the next file. return UNZ_OK if there is no problem return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

  **Result:** UNZ_OK if the file is found. It becomes the current file.
  UNZ_END_OF_LIST_OF_FILE if the file is not found

  **Call shape [`unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L11008):**

  ```lm2
  archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Try locate the file szFileName in the zipfile.
  For the iCaseSensitivity signification, see unzStringFileNameCompare

  </details>

  **C implementation:** [unzip.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1112)

  Source: [unzip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1104) · [unzip.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-237) · [LMX adapter: archive.lm2:10994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10994)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_66e0e9bcdded63f0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11202)

  **Call shape [`unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11202):**

  ```lm2
  archive\minizip\unzSetOffset(input_file input_pos)
  ```

  **C implementation:** [unzip.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1980)

  Source: [unzip.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-435) · [LMX adapter: archive.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11195)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7168f26e441cb5a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10976)

  Set the current file offset

  **Call shape [`unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L10976):**

  ```lm2
  archive\minizip\unzSetOffset64(input_file input_pos)
  ```

  **C implementation:** [unzip.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1963)

  Source: [unzip.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-433) · [LMX adapter: archive.lm2:10968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10968) · [unzip.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-434) · [LMX adapter: archive.lm2:10968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10968)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_97d995308904cca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10770)

  Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

  **Call shape [`unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L10770):**

  ```lm2
  archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
  ```

  **C implementation:** [unzip.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-301)

  Source: [unzip.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-292) · [unzip.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-154) · [LMX adapter: archive.lm2:10757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10757)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7663e78276659375).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L802)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L802):**

  ```lm2
  archive\kuba_zip\zip_entry_comp_size(input_zip)
  ```

  <a id="worked-capi_00c60ebb8e58b467"></a>
  **LMX example · `zip_entry_comp_size`**

  Compare the result of `zip_entry_comp_size` with a threshold of 16, including the boundary.

  ```lm2
  ulonglong: measured := archive\kuba_zip\zip_entry_comp_size(zip)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [zip.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2389)

  Source: [zip.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-353) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-360) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_00c60ebb8e58b467).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:360 (kuba_zip: zip_entry_comp_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-360) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L809)

  Returns byte offset of the current zip entry in the archive's central directory.

  **Result:** the offset in bytes.

  **Call shape [`zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L809):**

  ```lm2
  archive\kuba_zip\zip_entry_dir_offset(input_zip)
  ```

  **C implementation:** [zip.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2397)

  Source: [zip.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-371) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-379) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2beb7545f08ce267).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:379 (kuba_zip: zip_entry_dir_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-379) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L816)

  Returns the current zip entry's local header file offset in bytes.

  **Result:** the entry's local header file offset in bytes.

  **Call shape [`zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L816):**

  ```lm2
  archive\kuba_zip\zip_entry_header_offset(input_zip)
  ```

  **C implementation:** [zip.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2401)

  Source: [zip.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-381) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-388) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_2e8ec1f70a1f0c9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:388 (kuba_zip: zip_entry_header_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-388) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L780)

  Returns an index of the current zip entry.

  **Result:** the index on success, negative number (< 0) on error.

  **Call shape [`zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L780):**

  ```lm2
  archive\kuba_zip\zip_entry_index(input_zip)
  ```

  **C implementation:** [zip.c:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2334)

  Source: [zip.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-305) · [LMX adapter: archive.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766) · [zip.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-312) · [LMX adapter: archive.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_a6c3caf17c7afbd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:312 (kuba_zip: zip_entry_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-312) · [LMX adapter: archive.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)

- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L748)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L748):**

  ```lm2
  archive\kuba_zip\zip_entry_isdir(input_zip)
  ```

  **C implementation:** [zip.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2343)

  Source: [zip.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-314) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-322) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_912de4f45cdab70e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:322 (kuba_zip: zip_entry_isdir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-322) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L755)

  Determines if the current zip entry is a symlink.

  **Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
  error.

  **Call shape [`zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L755):**

  ```lm2
  archive\kuba_zip\zip_entry_issymlink(input_zip)
  ```

  **C implementation:** [zip.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2366)

  Source: [zip.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-324) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-332) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_24fc15f4a09683db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:332 (kuba_zip: zip_entry_issymlink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-332) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L730)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L730):**

  ```lm2
  archive\kuba_zip\zip_entry_name(input_zip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The main difference between user's entry name and local entry name
  is optional relative path.
  Following .ZIP File Format Specification - the path stored MUST not contain
  a drive or device letter, or a leading slash.
  All slashes MUST be forward slashes '/' as opposed to backwards slashes '\'
  for compatibility with Amiga and UNIX file systems etc.

  </details>

  **C implementation:** [zip.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2326)

  Source: [zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-289) · [LMX adapter: archive.lm2:723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-723) · [zip.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-303) · [LMX adapter: archive.lm2:723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-723)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_3b5826a9745bb4f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:303 (kuba_zip: zip_entry_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-303) · [LMX adapter: archive.lm2:723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-723)

- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L824)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L824):**

  ```lm2
  archive\kuba_zip\zip_entry_size(input_zip)
  ```

  **C implementation:** [zip.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2381)

  Source: [zip.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-334) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-342) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f65ca532064869ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:342 (kuba_zip: zip_entry_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-342) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L831)

  Returns the uncompressed size of the current zip entry.

  **Result:** the uncompressed size in bytes.

  **Call shape [`zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L831):**

  ```lm2
  archive\kuba_zip\zip_entry_uncomp_size(input_zip)
  ```

  **C implementation:** [zip.c:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2385)

  Source: [zip.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-344) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-351) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_229c88073ab9303c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:351 (kuba_zip: zip_entry_uncomp_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-351) · [LMX adapter: archive.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

- [`archive\zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L652)

  Returns the offset in the stream where the zip header is located.

  **Result:** the return code - 0 if successful, negative number (< 0) on error.

  **Call shape [`zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L652):**

  ```lm2
  archive\kuba_zip\zip_offset(input_zip input_offset)
  ```

  **C implementation:** [zip.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1717)

  Source: [zip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-228) · [LMX adapter: archive.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-643) · [zip.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-236) · [LMX adapter: archive.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-643)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_9d75fc1847b88a41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:236 (kuba_zip: zip_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-236) · [LMX adapter: archive.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-643)

<a id="example-capi_7663e78276659375"></a>
#### LMX example · `unzStringFileNameCompare`

Supply C strings `Report.xml` and `report.XML`. Choose mode 2 for case-insensitive comparison.

```lm2
SameEntryName:
    const: @char: first
    const: @char: second
    return: int
    run:
        int: mode := 2
        int: order := archive\minizip\unzStringFileNameCompare(first second mode)
        return: order = 0
```

The comparison returns 0. The method treats the names as equal independently of platform defaults.

[`unzStringFileNameCompare`](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7663e78276659375) · [Reference inputs](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L56) · [Call check](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2#L71)

**Practical examples**

- [Write ZIP with classic MiniZip](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#scenario-more_data_minizip_entry)

<a id="example-capi_f65ca532064869ff"></a>
#### LMX example · `zip_entry_size`

Open a ZIP entry containing the three bytes `abc`. Before reading it, check whether a four-byte buffer is large enough.

```lm2
EntryFitsBuffer:
    @archive\kuba_zip\struct_zip_t: archiveFile
    return: int
    run:
        ulonglong: size := archive\kuba_zip\zip_entry_size(archiveFile)
        return: size <= 4
```

The uncompressed size is 3. This is the required capacity even if the entry takes more space in the archive.

[`zip_entry_size`](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f65ca532064869ff) · [Reference inputs](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2#L60)

**Practical examples**

- [Store a named file in ZIP](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#scenario-more_data_kuba_zip_entry)

### Archive state and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `file`, `zip`, `zipname` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `errnum`, `err`, `mz_err`, `err_num` | An error code used to obtain text or clear state. In gzerror, errnum receives the stream’s last error code. |
| `szComment`, `uSizeBuf`, `buf`, `len` | Storage for a comment or extra field and the permitted write length. |
| `level`, `mode`, `stream`, `zipname`, `password`, `size` | ZIP-stream settings: source, open mode, compression level and password; size specifies the length of an in-memory source. |

- [`archive\gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12331)

  Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending. The advantage to using these instead of gzclose() is that they avoid linking in zlib compression or decompression code that is not used when only reading or only writing respectively. If gzclose() is used, then both compression and decompression code will be included the application when linking to a static zlib library.

  **Call shape [`gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12331):**

  ```lm2
  archive\zlib\gzerror(input_file input_errnum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-517)

  Source: [gzlib.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-516) · [zlib.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1774) · [LMX adapter: archive.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12320)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_2e5cfd16b44b5c42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8121)

  **Call shape [`mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8121):**

  ```lm2
  archive\microtar\mtar_strerror(input_err)
  ```

  **C implementation:** [microtar.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-140)

  Source: [microtar.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-63) · [LMX adapter: archive.lm2:8116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8116)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_e87b93434283606d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:63 (microtar: mtar_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-63) · [LMX adapter: archive.lm2:8116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8116)

- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10288)

  **Call shape [`mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10288):**

  ```lm2
  archive\miniz\mz_zip_clear_last_error(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4704)

  Source: [miniz_zip.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-258) · [LMX adapter: archive.lm2:10283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10283)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_099c57af46554ca3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:258 (miniz: mz_zip_clear_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-258) · [LMX adapter: archive.lm2:10283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10283)

- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10279)

  **Call shape [`mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L10279):**

  ```lm2
  archive\miniz\mz_zip_get_archive_size(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4821)

  Source: [miniz_zip.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-247) · [LMX adapter: archive.lm2:10269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10269)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f720f9c2ca0bc019).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:247 (miniz: mz_zip_get_archive_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-247) · [LMX adapter: archive.lm2:10269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10269)

- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10336)

  The current max supported size is <= MZ_UINT32_MAX.

  **Call shape [`mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L10336):**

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

  **C implementation:** [miniz_zip.c:4808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4808)

  Source: [miniz_zip.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-289) · [LMX adapter: archive.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10330) · [miniz_zip.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-290) · [LMX adapter: archive.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10330)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_677316e56f9910b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:290 (miniz: mz_zip_get_central_dir_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-290) · [LMX adapter: archive.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10330)

- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10326)

  **Call shape [`mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L10326):**

  ```lm2
  archive\miniz\mz_zip_get_cfile(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4835)

  Source: [miniz_zip.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-249) · [LMX adapter: archive.lm2:10321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10321)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3df01b7b32766438).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:249 (miniz: mz_zip_get_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-249) · [LMX adapter: archive.lm2:10321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10321)

- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L10137)

  **Call shape [`mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L10137):**

  ```lm2
  archive\miniz\mz_zip_get_error_string(input_mz_err)
  ```

  **C implementation:** [miniz_zip.c:4722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4722)

  Source: [miniz_zip.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-260) · [LMX adapter: archive.lm2:10132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10132)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6df54e900dd639c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:260 (miniz: mz_zip_get_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-260) · [LMX adapter: archive.lm2:10132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10132)

- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10293)

  **Call shape [`mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10293):**

  ```lm2
  archive\miniz\mz_zip_get_last_error(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4709)

  Source: [miniz_zip.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-259) · [LMX adapter: archive.lm2:10283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10283)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ea8d3f33599b4797).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:259 (miniz: mz_zip_get_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-259) · [LMX adapter: archive.lm2:10283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10283)

- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10308)

  ------------------- Misc utils

  **Call shape [`mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L10308):**

  ```lm2
  archive\miniz\mz_zip_get_mode(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4673)

  Source: [miniz_zip.c:4671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4671) · [miniz_zip.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-241) · [LMX adapter: archive.lm2:10302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10302)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c95dbd979ed5591f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:241 (miniz: mz_zip_get_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-241) · [LMX adapter: archive.lm2:10302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10302)

- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10317)

  **Call shape [`mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L10317):**

  ```lm2
  archive\miniz\mz_zip_get_type(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4678)

  Source: [miniz_zip.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-242) · [LMX adapter: archive.lm2:10312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10312)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6d359dfce558031b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:242 (miniz: mz_zip_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-242) · [LMX adapter: archive.lm2:10312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10312)

- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L10235)

  A file is considered zip64 if it contained a zip64 end of central directory marker, or if it contained any zip64 extended file information fields in the central directory.

  **Call shape [`mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L10235):**

  ```lm2
  archive\miniz\mz_zip_is_zip64(input_pZip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Just because the archive is not zip64 doesn't necessarily mean it doesn't have Zip64 extended information extra field, argh.

  </details>

  **C implementation:** [miniz_zip.c:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4800)

  Source: [miniz_zip.c:4799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4799) · [miniz_zip.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-285) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fc118c6b35ce121c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:286 (miniz: mz_zip_is_zip64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-286) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10298)

  **Call shape [`mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L10298):**

  ```lm2
  archive\miniz\mz_zip_peek_last_error(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4696)

  Source: [miniz_zip.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-257) · [LMX adapter: archive.lm2:10283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10283)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_e9df8140cd0e9383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:257 (miniz: mz_zip_peek_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-257) · [LMX adapter: archive.lm2:10283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10283)

- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9624)

  Note that the m_last_error functionality is not thread safe.

  **Call shape [`mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9624):**

  ```lm2
  archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
  ```

  **C implementation:** [miniz_zip.c:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4683)

  Source: [miniz_zip.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-255) · [LMX adapter: archive.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9616) · [miniz_zip.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-256) · [LMX adapter: archive.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9616)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_77f6932b6bb735b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:256 (miniz: mz_zip_set_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-256) · [LMX adapter: archive.lm2:9616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9616)

- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11680)

  Addition for GDAL : START

  **Call shape [`unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11680):**

  ```lm2
  archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
  ```

  **C implementation:** [unzip.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1524)

  Source: [unzip.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1522) · [unzip.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-325) · [LMX adapter: archive.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11674)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_fa8be89d24bf47e5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L11024)

  Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

  **Call shape [`unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L11024):**

  ```lm2
  archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the global comment string of the ZipFile, in the szComment buffer.
  uSizeBuf is the size of the szComment buffer.
  return the number of byte copied or an error code <0

  </details>

  **C implementation:** [unzip.c:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1913)

  Source: [unzip.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1908) · [unzip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-211) · [LMX adapter: archive.lm2:11013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11013)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e1c12f37dd13b9a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11217)

  return 1 if the end of file was reached, 0 elsewhere

  **Call shape [`unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L11217):**

  ```lm2
  archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read extra field from the current file (opened by unzOpenCurrentFile)
  This is the local-header version of the extra field (sometimes, there is
  more info in the local-header version than in the central-header)

  if buf==NULL, it return the size of the local extra field that can be read

  if buf!=NULL, len is the size of the buffer, the extra header is copied in
  buf.
  the return value is the number of bytes copied in buf, or (if <0)
  the error code

  </details>

  **C implementation:** [unzip.c:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1820)

  Source: [unzip.c:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1808) · [unzip.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-407) · [LMX adapter: archive.lm2:11207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11207)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0b2b96eeee1a3952).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11735)

  Give the current position in uncompressed data

  **Call shape [`unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11735):**

  ```lm2
  archive\minizip\unzeof(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return 1 if the end of file was reached, 0 elsewhere

  </details>

  **C implementation:** [unzip.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1789)

  Source: [unzip.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1786) · [unzip.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-402) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1ee9a514ffe55428).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unztell`](../../docs/core_catalog/bindings/archive.lm2#L11755)

  Read bytes from the current file (opened by unzOpenCurrentFile) buf contain buffer where data must be copied len the size of buf.

  **Call shape [`unztell`](../../docs/core_catalog/bindings/archive.lm2#L11755):**

  ```lm2
  archive\minizip\unztell(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return the number of byte copied if some bytes are copied
  return 0 if the end of file was reached
  return <0 with error code if there is an error
  (UNZ_ERRNO for IO error, or zLib error for uncompress error)

  Give the current position in uncompressed data

  </details>

  **C implementation:** [unzip.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1756)

  Source: [unzip.c:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1753) · [unzip.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-388) · [LMX adapter: archive.lm2:11748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11748)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_77e0ca4e49272a13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11691)

  **Call shape [`unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11691):**

  ```lm2
  archive\minizip\unztell64(input_file)
  ```

  **C implementation:** [unzip.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1770)

  Source: [unzip.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-401) · [LMX adapter: archive.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11674)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_3cab8238d2b9846a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L520)

  Opens zip archive from existing FILE stream with compression level using the given mode. The function additionally returns @param errnum - The stream will not be closed when calling zip_close.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L520):**

  ```lm2
  archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
  ```

  **C implementation:** [zip.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3237)

  Source: [zip.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-662) · [LMX adapter: archive.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-505) · [zip.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-678) · [LMX adapter: archive.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-505)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_e02077be556131c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:678 (kuba_zip: zip_cstream_openwitherror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-678) · [LMX adapter: archive.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-505)

- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L773)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L773):**

  ```lm2
  archive\kuba_zip\zip_entries_total(input_zip)
  ```

  **C implementation:** [zip.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2947)

  Source: [zip.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-505) · [LMX adapter: archive.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766) · [zip.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-514) · [LMX adapter: archive.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_cafd60720e1ee524).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:514 (kuba_zip: zip_entries_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-514) · [LMX adapter: archive.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)

- [`archive\zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L762)

  Determines if the archive has a zip64 end of central directory headers.

  **Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
  error.

  **Call shape [`zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L762):**

  ```lm2
  archive\kuba_zip\zip_is64(input_zip)
  ```

  **C implementation:** [zip.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1708)

  Source: [zip.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-218) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-226) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_530dcb56943e3feb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:226 (kuba_zip: zip_is64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-226) · [LMX adapter: archive.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L380)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L380):**

  ```lm2
  archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
  ```

  **C implementation:** [zip.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1594)

  Source: [zip.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-195) · [LMX adapter: archive.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-364) · [zip.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-208) · [LMX adapter: archive.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-364)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_4c9bd5bcf68436db).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:208 (kuba_zip: zip_open_with_password_and_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-208) · [LMX adapter: archive.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-364)

- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L399)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L399):**

  ```lm2
  archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
  ```

  **C implementation:** [zip.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1487)

  Source: [zip.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-162) · [LMX adapter: archive.lm2:385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-385) · [zip.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-177) · [LMX adapter: archive.lm2:385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-385)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_91d8527519970d95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:177 (kuba_zip: zip_openwitherror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-177) · [LMX adapter: archive.lm2:385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-385)

- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L481)

  Opens zip archive stream into memory. The function additionally returns @param errnum -

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L481):**

  ```lm2
  archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
  ```

  **C implementation:** [zip.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3077)

  Source: [zip.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-602) · [LMX adapter: archive.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-464) · [zip.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-619) · [LMX adapter: archive.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-464)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_954666ac4401e4b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:619 (kuba_zip: zip_stream_openwitherror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-619) · [LMX adapter: archive.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-464)

- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L289)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L289):**

  ```lm2
  archive\kuba_zip\zip_strerror(input_errnum)
  ```

  **C implementation:** [zip.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-355)

  Source: [zip.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-131) · [LMX adapter: archive.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-282) · [zip.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-137) · [LMX adapter: archive.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-282)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_28d1d364fc475166).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:137 (kuba_zip: zip_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-137) · [LMX adapter: archive.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-282)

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

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6430)

  SzArEx_Extract extracts file from archive

  **Call shape [`SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L6430):**

  ```lm2
  archive\lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  outBuffer must be 0 before first call for each new archive.

  Extracting cache:
  If you need to decompress more than one file, you can send
  these values from previous call:
  blockIndex,
  outBuffer,
  outBufferSize
  You can consider "*outBuffer" as cache of solid block. If your archive is solid,
  it will increase decompression speed.

  If you use external function, you can declare these 3 cache variables
  (blockIndex, outBuffer, outBufferSize) as static in that external function.

  Free *outBuffer and set *outBuffer to 0, if you want to flush cache.

  </details>

  **C implementation:** [7zArcIn.c:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1603)

  Source: [7z.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-155) · [LMX adapter: archive.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6406) · [7z.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-175) · [LMX adapter: archive.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6406)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_129fb708ed963e15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8410)

  TODO: Perhaps add an option to leave the existing central dir in place in case the add dies? We could then truncate the file (so the old central dir would be at the end) if something goes wrong.

  **Call shape [`mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8410):**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
  ```

  **C implementation:** [miniz_zip.c:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4525)

  Source: [miniz_zip.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-436) · [LMX adapter: archive.lm2:8389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8389) · [miniz_zip.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-437) · [LMX adapter: archive.lm2:8389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8389)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_a41c31a5fb0745bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:437 (miniz: mz_zip_add_mem_to_archive_file_in_place)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-437) · [LMX adapter: archive.lm2:8389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8389)

- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8436)

  **Call shape [`mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8436):**

  ```lm2
  archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
  ```

  **C implementation:** [miniz_zip.c:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4530)

  Source: [miniz_zip.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-438) · [LMX adapter: archive.lm2:8415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8415)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_aa4632b7dca09c00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:438 (miniz: mz_zip_add_mem_to_archive_file_in_place_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-438) · [LMX adapter: archive.lm2:8415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8415)

- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8455)

  Returns NULL on failure.

  **Call shape [`mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8455):**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
  ```

  **C implementation:** [miniz_zip.c:4662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4662)

  Source: [miniz_zip.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-443) · [LMX adapter: archive.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8441) · [miniz_zip.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-444) · [LMX adapter: archive.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8441)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_606d07360d716d0f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:444 (miniz: mz_zip_extract_archive_file_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-444) · [LMX adapter: archive.lm2:8441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8441)

- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8384)

  **Call shape [`mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8384):**

  ```lm2
  archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
  ```

  **C implementation:** [miniz_zip.c:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4623)

  Source: [miniz_zip.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-445) · [LMX adapter: archive.lm2:8367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8367)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8e41cdb6c3e1f423).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:445 (miniz: mz_zip_extract_archive_file_to_heap_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-445) · [LMX adapter: archive.lm2:8367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8367)

- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L536)

  Deletes zip archive entries.

  **Result:** the number of deleted entries, or negative number (< 0) on error.

  **Call shape [`zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L536):**

  ```lm2
  archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
  ```

  <a id="worked-capi_58c22a1bf46c20dd"></a>
  **LMX example · `zip_entries_delete`**

  Collect the inputs of `zip_entries_delete` in one method description.

  ```lm2
  ReadZipEntriesDelete:
      @archive\kuba_zip\struct_zip_t: zip
      const: @[]@char: entries
      size_t: len
      return: native_ssize_t
      run:
          return: archive\kuba_zip\zip_entries_delete(zip entries len)
  ```

  Calling `run` yields a `native_ssize_t` value that another method of the same input type can receive.

  **C implementation:** [zip.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2958)

  Source: [zip.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-518) · [LMX adapter: archive.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-525) · [zip.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-526) · [LMX adapter: archive.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-525)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_58c22a1bf46c20dd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:526 (kuba_zip: zip_entries_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-526) · [LMX adapter: archive.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-525)

- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L682)

  Deletes zip archive entries.

  **Result:** the number of deleted entries, or negative number (< 0) on error.

  **Call shape [`zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L682):**

  ```lm2
  archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
  ```

  **C implementation:** [zip.c:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2996)

  Source: [zip.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-529) · [LMX adapter: archive.lm2:671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-671) · [zip.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-537) · [LMX adapter: archive.lm2:671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-671)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_7310ee83d2f9a8a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:537 (kuba_zip: zip_entries_deletebyindex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-537) · [LMX adapter: archive.lm2:671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-671)

- [`archive\zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L323)

  Extracts a zip archive file into directory.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L323):**

  ```lm2
  archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If on_extract_entry is not NULL, the callback will be called after
  successfully extracted each zip entry.
  Returning a negative value from the callback will cause abort and return an
  error. The last argument (void *arg) is optional, which you can use to pass
  data to the on_extract_entry callback.

  </details>

  **C implementation:** [zip.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3382)

  Source: [zip.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-706) · [LMX adapter: archive.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-310) · [zip.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-722) · [LMX adapter: archive.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-310)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_d77a201e748c0329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:722 (kuba_zip: zip_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-722) · [LMX adapter: archive.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-310)

- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L419)

  Extracts a zip archive stream into directory.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L419):**

  ```lm2
  archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If on_extract is not NULL, the callback will be called after
  successfully extracted each zip entry.
  Returning a negative value from the callback will cause abort and return an
  error. The last argument (void *arg) is optional, which you can use to pass
  data to the on_extract callback.

  </details>

  **C implementation:** [zip.c:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3039)

  Source: [zip.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-545) · [LMX adapter: archive.lm2:404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-404) · [zip.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-563) · [LMX adapter: archive.lm2:404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-404)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_4fa962875eff8aa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:563 (kuba_zip: zip_stream_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-563) · [LMX adapter: archive.lm2:404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-404)

### Opening and finalizing archives

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `flags`, `level`, `password` | Entry format and settings: compression method and level, flags, raw/ZIP64 mode and protection settings where supported by the operation. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | An archive source or destination: a path, an open file or an in-memory region with its length. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Allocation reserves and offsets control archive placement. When finalizing a heap archive, ppBuf and pSize receive its buffer and size. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Archive API state and its allocators or file callbacks. Cleanup uses the same set of functions as creation. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5792)

  **Call shape [`SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L5792):**

  ```lm2
  archive\lzma_sdk\SzArEx_Free(input_p input_alloc)
  ```

  Source: [7z.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-136) · [LMX adapter: archive.lm2:5786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5786)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_045ea1790a6ee0bc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7315)

  **Call shape [`SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L7315):**

  ```lm2
  archive\lzma_sdk\SzArEx_Init(input_p)
  ```

  Source: [7z.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-135) · [LMX adapter: archive.lm2:7311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7311)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e593529153a14804).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5781)

  SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

  **Call shape [`SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L5781):**

  ```lm2
  archive\lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
  ```

  **C implementation:** [7zArcIn.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-1593)

  Source: [7z.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-188) · [LMX adapter: archive.lm2:5768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5768) · [7z.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-199) · [LMX adapter: archive.lm2:5768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5768)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_095cda4e784a1bfd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8269)

  **Call shape [`mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8269):**

  ```lm2
  archive\microtar\mtar_close(input_tar)
  ```

  **C implementation:** [microtar.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-211)

  Source: [microtar.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-66) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_cca171f37c2023c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:66 (microtar: mtar_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-66) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8274)

  **Call shape [`mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8274):**

  ```lm2
  archive\microtar\mtar_finalize(input_tar)
  ```

  **C implementation:** [microtar.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-373)

  Source: [microtar.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-79) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_111876a16fbcacac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:79 (microtar: mtar_finalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-79) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

- [`archive\mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8147)

  **Call shape [`mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8147):**

  ```lm2
  archive\microtar\mtar_open(input_tar input_filename input_mode)
  ```

  **C implementation:** [microtar.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-177)

  Source: [microtar.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-65) · [LMX adapter: archive.lm2:8138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8138)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_0ee291788cf66b28).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:65 (microtar: mtar_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-65) · [LMX adapter: archive.lm2:8138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8138)

  <a id="scenario-more_systems_tar_member"></a>
  **Write and locate a named TAR member**

  Create a TAR archive containing notes.txt and the text “milk, bread”. Finalizing writes the format’s terminating empty blocks.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_microtar.lm2"

  MoreSystemsTarMember:
      return: int
      run:
          archive\microtar\mtar_t: tar
          archive\microtar\mtar_header_t: header
          []char: text := "milk, bread"
          [12]char: restored
          Standard\memset(@restored[0] 0 12)
          Standard\assert(archive\microtar\mtar_open(@tar "notes.tar" "w") = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_write_file_header(@tar "notes.txt" 11) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_write_data(@tar @text[0] 11) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_finalize(@tar) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_close(@tar) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_open(@tar "notes.tar" "r") = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(archive\microtar\mtar_find(@tar "notes.txt" @header) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(header\size = 11)
          Standard\assert(archive\microtar\mtar_read_data(@tar @restored[0] 11) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(Standard\strcmp(@restored[0] @text[0]) = 0)
          Standard\assert(archive\microtar\mtar_close(@tar) = MicrotarNative\MTAR_ESUCCESS())
          Standard\assert(Standard\remove("notes.tar") = 0)
          Standard\puts("TAR: notes.txt contains 11 bytes")
          return: 0
  ```

  Looking up the member by name returns its length, and reading restores all 11 bytes. Close the archive and remove the temporary file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.lm3&lang=en&ref=main#line-1)

- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8284)

  **Call shape [`mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8284):**

  ```lm2
  archive\microtar\mtar_rewind(input_tar)
  ```

  **C implementation:** [microtar.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-223)

  Source: [microtar.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-69) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_06b4c6c00e0ad7a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:69 (microtar: mtar_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-69) · [LMX adapter: archive.lm2:8264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8264)

- [`archive\mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8239)

  **Call shape [`mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8239):**

  ```lm2
  archive\microtar\mtar_seek(input_tar input_pos)
  ```

  **C implementation:** [microtar.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-216)

  Source: [microtar.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-68) · [LMX adapter: archive.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8232)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_microtar.md#method-capi_a978d58cd6b21922).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [C source: microtar.h:68 (microtar: mtar_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-68) · [LMX adapter: archive.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8232)

- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L10228)

  Universal end function - calls either mz_zip_reader_end() or mz_zip_writer_end().

  **Call shape [`mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L10228):**

  ```lm2
  archive\miniz\mz_zip_end(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4876)

  Source: [miniz_zip.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-352) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222) · [miniz_zip.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-353) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21edc3a5dfdb25e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:353 (miniz: mz_zip_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-353) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9425)

  Reads n bytes of raw archive data, starting at file offset file_ofs, to pBuf.

  **Call shape [`mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9425):**

  ```lm2
  archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
  ```

  **C implementation:** [miniz_zip.c:4842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4842)

  Source: [miniz_zip.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-251) · [LMX adapter: archive.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9413) · [miniz_zip.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-252) · [LMX adapter: archive.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9413)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cfe6ba38ba6a2fd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:252 (miniz: mz_zip_read_archive_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-252) · [LMX adapter: archive.lm2:9413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9413)

- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L10242)

  Ends archive reading, freeing all allocations, and closing the input archive file if mz_zip_reader_init_file() was used.

  **Call shape [`mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L10242):**

  ```lm2
  archive\miniz\mz_zip_reader_end(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1012)

  Source: [miniz_zip.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-232) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222) · [miniz_zip.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-233) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_df964912ef8e0cf4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:233 (miniz: mz_zip_reader_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-233) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9408)

  These functions read and validate the archive's central directory.

  **Call shape [`mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9408):**

  ```lm2
  archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1016)

  Source: [miniz_zip.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-214) · [LMX adapter: archive.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9397) · [miniz_zip.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-215) · [LMX adapter: archive.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9397)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_e4c7bf92a2047e04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:215 (miniz: mz_zip_reader_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-215) · [LMX adapter: archive.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9397)

- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9657)

  The FILE will NOT be closed when mz_zip_reader_end() is called.

  **Call shape [`mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9657):**

  ```lm2
  archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1151)

  Source: [miniz_zip.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-228) · [LMX adapter: archive.lm2:9643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9643) · [miniz_zip.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-229) · [LMX adapter: archive.lm2:9643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9643)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_7636df47a151009c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:229 (miniz: mz_zip_reader_init_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-229) · [LMX adapter: archive.lm2:9643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9643)

- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9146)

  actual_archive_size is the true total size of the archive, which may be smaller than the file's actual size on disk. If zero the entire file is treated as the archive.

  **Call shape [`mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9146):**

  ```lm2
  archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
  ```

  **C implementation:** [miniz_zip.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1092)

  Source: [miniz_zip.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-222) · [LMX adapter: archive.lm2:9134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9134) · [miniz_zip.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-223) · [LMX adapter: archive.lm2:9134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9134)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3d02419a21deb369).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:223 (miniz: mz_zip_reader_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-223) · [LMX adapter: archive.lm2:9134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9134)

- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9195)

  **Call shape [`mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9195):**

  ```lm2
  archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
  ```

  **C implementation:** [miniz_zip.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1097)

  Source: [miniz_zip.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-224) · [LMX adapter: archive.lm2:9181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9181)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0fa82d35d7c05e01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:224 (miniz: mz_zip_reader_init_file_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-224) · [LMX adapter: archive.lm2:9181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9181)

- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9325)

  **Call shape [`mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9325):**

  ```lm2
  archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1044)

  Source: [miniz_zip.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-217) · [LMX adapter: archive.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9313)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_292fc6aa020da570).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:217 (miniz: mz_zip_reader_init_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-217) · [LMX adapter: archive.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9313)

- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8932)

  Returns -1 if the file cannot be found.

  **Call shape [`mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8932):**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
  ```

  **C implementation:** [miniz_zip.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1470)

  Source: [miniz_zip.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-277) · [LMX adapter: archive.lm2:8920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8920) · [miniz_zip.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-278) · [LMX adapter: archive.lm2:8920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8920)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_84c7483c28731ef1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:278 (miniz: mz_zip_reader_locate_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-278) · [LMX adapter: archive.lm2:8920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8920)

- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8950)

  **Call shape [`mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8950):**

  ```lm2
  archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
  ```

  **C implementation:** [miniz_zip.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-1479)

  Source: [miniz_zip.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-279) · [LMX adapter: archive.lm2:8937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8937)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f4f78a04726e62a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:279 (miniz: mz_zip_reader_locate_file_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-279) · [LMX adapter: archive.lm2:8937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8937)

- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10249)

  Note for the archive to be valid, it *must* have been finalized before ending (this function will not do it for you).

  **Call shape [`mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L10249):**

  ```lm2
  archive\miniz\mz_zip_writer_end(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4519)

  Source: [miniz_zip.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-428) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222) · [miniz_zip.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-429) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_20b479f72a9b9e72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:429 (miniz: mz_zip_writer_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-429) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10255)

  An archive must be manually finalized by calling this function for it to be valid.

  **Call shape [`mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L10255):**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:4406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4406)

  Source: [miniz_zip.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-420) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222) · [miniz_zip.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-421) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_70e24b1555acbb44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:421 (miniz: mz_zip_writer_finalize_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-421) · [LMX adapter: archive.lm2:10222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10222)

- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9689)

  The heap block will be allocated using the mz_zip_archive's alloc/realloc callbacks.

  **Call shape [`mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9689):**

  ```lm2
  archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
  ```

  **C implementation:** [miniz_zip.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-4494)

  Source: [miniz_zip.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-424) · [LMX adapter: archive.lm2:9679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9679) · [miniz_zip.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-425) · [LMX adapter: archive.lm2:9679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9679)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9aa063607a9573ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:425 (miniz: mz_zip_writer_finalize_heap_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-425) · [LMX adapter: archive.lm2:9679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9679)

- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9379)

  The output is streamable, i.e. file_ofs in mz_file_write_func always increases only by n

  **Call shape [`mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9379):**

  ```lm2
  archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
  ```

  **C implementation:** [miniz_zip.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2859)

  Source: [miniz_zip.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-361) · [LMX adapter: archive.lm2:9371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9371) · [miniz_zip.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-362) · [LMX adapter: archive.lm2:9371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9371)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5d3c30f1d34ec896).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:362 (miniz: mz_zip_writer_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-362) · [LMX adapter: archive.lm2:9371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9371)

- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9638)

  **Call shape [`mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9638):**

  ```lm2
  archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
  ```

  **C implementation:** [miniz_zip.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2966)

  Source: [miniz_zip.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-371) · [LMX adapter: archive.lm2:9629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9629)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d3f3879afaa98d9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:371 (miniz: mz_zip_writer_init_cfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-371) · [LMX adapter: archive.lm2:9629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9629)

- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9160)

  **Call shape [`mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9160):**

  ```lm2
  archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
  ```

  **C implementation:** [miniz_zip.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2914)

  Source: [miniz_zip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-369) · [LMX adapter: archive.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9151)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_67c431d4531c4df0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:369 (miniz: mz_zip_writer_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-369) · [LMX adapter: archive.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9151)

- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9176)

  **Call shape [`mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9176):**

  ```lm2
  archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
  ```

  **C implementation:** [miniz_zip.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2919)

  Source: [miniz_zip.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-370) · [LMX adapter: archive.lm2:9165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9165)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_99d878f08204a54f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:370 (miniz: mz_zip_writer_init_file_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-370) · [LMX adapter: archive.lm2:9165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9165)

- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8874)

  the archive is finalized the file's central directory will be hosed.

  **Call shape [`mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L8874):**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
  ```

  **C implementation:** [miniz_zip.c:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-3075)

  Source: [miniz_zip.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-379) · [LMX adapter: archive.lm2:8866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8866) · [miniz_zip.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-380) · [LMX adapter: archive.lm2:8866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8866)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d5809562365996a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:380 (miniz: mz_zip_writer_init_from_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-380) · [LMX adapter: archive.lm2:8866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8866)

- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9115)

  **Call shape [`mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9115):**

  ```lm2
  archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
  ```

  **C implementation:** [miniz_zip.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2987)

  Source: [miniz_zip.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-381) · [LMX adapter: archive.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9106)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f3820213b9243617).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:381 (miniz: mz_zip_writer_init_from_reader_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-381) · [LMX adapter: archive.lm2:9106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9106)

- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9703)

  **Call shape [`mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9703):**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
  ```

  **C implementation:** [miniz_zip.c:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2892)

  Source: [miniz_zip.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-365) · [LMX adapter: archive.lm2:9694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9694)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ea7a21b05a1a8db5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:365 (miniz: mz_zip_writer_init_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-365) · [LMX adapter: archive.lm2:9694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9694)

- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9719)

  **Call shape [`mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9719):**

  ```lm2
  archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2864)

  Source: [miniz_zip.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-366) · [LMX adapter: archive.lm2:9708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9708)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d44c78959e5cd605).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:366 (miniz: mz_zip_writer_init_heap_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-366) · [LMX adapter: archive.lm2:9708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9708)

- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9393)

  **Call shape [`mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9393):**

  ```lm2
  archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
  ```

  **C implementation:** [miniz_zip.c:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-2810)

  Source: [miniz_zip.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-363) · [LMX adapter: archive.lm2:9384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9384)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_db91236935cc660b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:363 (miniz: mz_zip_writer_init_v2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-363) · [LMX adapter: archive.lm2:9384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9384)

- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10345)

  Important: This must be done before passing the struct to any mz_zip functions.

  **Call shape [`mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L10345):**

  ```lm2
  archive\miniz\mz_zip_zero_struct(input_pZip)
  ```

  **C implementation:** [miniz_zip.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=en#line-959)

  Source: [miniz_zip.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-238) · [LMX adapter: archive.lm2:10340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10340) · [miniz_zip.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-239) · [LMX adapter: archive.lm2:10340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10340)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0719b95f14a76238).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_zip.h:239 (miniz: mz_zip_zero_struct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=en#line-239) · [LMX adapter: archive.lm2:10340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10340)

- [`archive\unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11702)

  Open a Zip file, like unz64Open, but provide a set of file low level API for read/write the zip file (see ioapi.h)

  **Call shape [`unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11702):**

  ```lm2
  archive\minizip\unzClose(input_file)
  ```

  <a id="worked-capi_e62997b436c6391e"></a>
  **LMX example · `unzClose`**

  Compare the result of `unzClose` with a reference value `expected` of the same type.

  ```lm2
  int: observed := archive\minizip\unzClose(file)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Close a ZipFile opened with unzOpen.
  If there is files inside the .Zip opened with unzOpenCurrentFile (see later),
  these files MUST be closed with unzCloseCurrentFile before call unzClose.
  return UNZ_OK if there is no problem.

  </details>

  **C implementation:** [unzip.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-668)

  Source: [unzip.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-663) · [unzip.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-194) · [LMX adapter: archive.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e62997b436c6391e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10722)

  Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

  **Call shape [`unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L10722):**

  ```lm2
  archive\minizip\unzOpen(input_path)
  ```

  **C implementation:** [unzip.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-655)

  Source: [unzip.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-157) · [LMX adapter: archive.lm2:10714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10714) · [unzip.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-167) · [LMX adapter: archive.lm2:10714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10714)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_7ffb05db4a74ddd6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10819)

  Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip".

  **Call shape [`unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10819):**

  ```lm2
  archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip". If the zipfile cannot be opened (file don't exist or in not valid), the return value is NULL. Else, the return value is a unzFile Handle, usable with other function of this unzip package. the "64" function take a const void* pointer, because the path is just the value passed to the open64_file_func callback. Under Windows, if UNICODE is defined, using fill_fopen64_filefunc, the path is a pointer to a wide unicode string (LPCTSTR is LPCWSTR), so const char* does not describe the reality

  </details>

  **C implementation:** [unzip.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-628)

  Source: [unzip.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-169) · [LMX adapter: archive.lm2:10809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10809) · [unzip.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-185) · [LMX adapter: archive.lm2:10809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10809)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_26f05af6945b412b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10888)

  Open a Zip file, like unzOpen, but provide a set of file low level API for read/write the zip file (see ioapi.h)

  **Call shape [`unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10888):**

  ```lm2
  archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
  ```

  **C implementation:** [unzip.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-640)

  Source: [unzip.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-187) · [LMX adapter: archive.lm2:10878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10878) · [unzip.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-192) · [LMX adapter: archive.lm2:10878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10878)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_0cef6383b6d85974).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10733)

  **Call shape [`unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10733):**

  ```lm2
  archive\minizip\unzOpen64(input_path)
  ```

  **C implementation:** [unzip.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-659)

  Source: [unzip.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-168) · [LMX adapter: archive.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10727)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_df6cfdd7f86c6f30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10752)

  Repair a ZIP file (missing central directory)

  **Call shape [`unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L10752):**

  ```lm2
  archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
  ```

  **C implementation:** [mztools.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=en#line-33)

  Source: [mztools.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=en#line-20) · [LMX adapter: archive.lm2:10738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10738) · [mztools.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=en#line-25) · [LMX adapter: archive.lm2:10738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10738)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_8eee807b56a7a573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zip_close`](../../docs/core_catalog/bindings/archive.lm2#L840)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_close`](../../docs/core_catalog/bindings/archive.lm2#L840):**

  ```lm2
  archive\kuba_zip\zip_close(input_zip)
  ```

  **C implementation:** [zip.c:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1685)

  Source: [zip.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-211) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zip.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-216) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_8ac385023df4bdf0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:216 (kuba_zip: zip_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-216) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

- [`archive\zip_create`](../../docs/core_catalog/bindings/archive.lm2#L305)

  Creates a new archive and puts files into a single zip archive.

  **Result:** the return code - 0 on success, negative number (< 0) on error.

  **Call shape [`zip_create`](../../docs/core_catalog/bindings/archive.lm2#L305):**

  ```lm2
  archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
  ```

  **C implementation:** [zip.c:3333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3333)

  Source: [zip.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-690) · [LMX adapter: archive.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-294) · [zip.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-699) · [LMX adapter: archive.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-294)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_cd79a07b71af3108).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:699 (kuba_zip: zip_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-699) · [LMX adapter: archive.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-294)

- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L846)

  Closes the zip archive, releases resources - always finalize. This function is an alias for zip_close function.

  **Call shape [`zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L846):**

  ```lm2
  archive\kuba_zip\zip_cstream_close(input_zip)
  ```

  **C implementation:** [zip.c:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3327)

  Source: [zip.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-680) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zip.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-686) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_51d14c89a1023d41).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:686 (kuba_zip: zip_cstream_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-686) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L500)

  Opens zip archive from existing FILE stream with compression level using the given mode. The stream will not be closed when calling zip_close.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L500):**

  ```lm2
  archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
  ```

  **C implementation:** [zip.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3232)

  Source: [zip.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-645) · [LMX adapter: archive.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-486) · [zip.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-659) · [LMX adapter: archive.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-486)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_605708a1f79615e9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:659 (kuba_zip: zip_cstream_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-659) · [LMX adapter: archive.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-486)

- [`archive\zip_open`](../../docs/core_catalog/bindings/archive.lm2#L340)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_open`](../../docs/core_catalog/bindings/archive.lm2#L340):**

  ```lm2
  archive\kuba_zip\zip_open(input_zipname input_level input_mode)
  ```

  **C implementation:** [zip.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1482)

  Source: [zip.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-147) · [LMX adapter: archive.lm2:328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-328) · [zip.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-159) · [LMX adapter: archive.lm2:328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-328)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_04eb4cc70b84b6f0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:159 (kuba_zip: zip_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-159) · [LMX adapter: archive.lm2:328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-328)

- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L359)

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

  Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

  **Call shape [`zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L359):**

  ```lm2
  archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
  ```

  **C implementation:** [zip.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1587)

  Source: [zip.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-179) · [LMX adapter: archive.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-345) · [zip.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-191) · [LMX adapter: archive.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-345)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_91cecfc8b91873e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:191 (kuba_zip: zip_open_with_password)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-191) · [LMX adapter: archive.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-345)

- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L852)

  Close zip archive releases resources.

  **Call shape [`zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L852):**

  ```lm2
  archive\kuba_zip\zip_stream_close(input_zip)
  ```

  **C implementation:** [zip.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3207)

  Source: [zip.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-636) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zip.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-643) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_852d4628b1e51572).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:643 (kuba_zip: zip_stream_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-643) · [LMX adapter: archive.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L638)

  Copy zip archive stream output buffer.

  **Result:** copy size

  **Call shape [`zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L638):**

  ```lm2
  archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
  ```

  **C implementation:** [zip.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3176)

  Source: [zip.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-624) · [LMX adapter: archive.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617) · [zip.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-633) · [LMX adapter: archive.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_3e8e7542a5e49038).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:633 (kuba_zip: zip_stream_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-633) · [LMX adapter: archive.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)

- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L439)

  Opens zip archive stream into memory.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L439):**

  ```lm2
  archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
  ```

  **C implementation:** [zip.c:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3059)

  Source: [zip.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-569) · [LMX adapter: archive.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-424) · [zip.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-584) · [LMX adapter: archive.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-424)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_6cf5f7a2e65c7a2d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:584 (kuba_zip: zip_stream_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-584) · [LMX adapter: archive.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-424)

- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L459)

  Opens zip archive stream into memory with a password.

  **Result:** the zip archive handler or NULL on error

  **Call shape [`zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L459):**

  ```lm2
  archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
  ```

  **C implementation:** [zip.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3065)

  Source: [zip.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-587) · [LMX adapter: archive.lm2:444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-444) · [zip.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-599) · [LMX adapter: archive.lm2:444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-444)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f55c5dab39ed07d4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:599 (kuba_zip: zip_stream_open_with_password)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-599) · [LMX adapter: archive.lm2:444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-444)

### Files and byte streams

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len`, `data` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `file`, `p`, `stream` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | The name and open mode select a file; position and origin specify a seek. processedSize reports transferred bytes, while flush controls buffered-write completion. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6919)

  **Call shape [`FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6919):**

  ```lm2
  archive\lzma_sdk\FileInStream_CreateVTable(input_p)
  ```

  **C implementation:** [7zFile.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-423)

  Source: [7zFile.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-77) · [LMX adapter: archive.lm2:6914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6914) · [7zFile.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-75) · [LMX adapter: archive.lm2:6914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6914)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1ae921a255d716a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6929)

  **Call shape [`FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6929):**

  ```lm2
  archive\lzma_sdk\FileOutStream_CreateVTable(input_p)
  ```

  **C implementation:** [7zFile.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-440)

  Source: [7zFile.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-87) · [LMX adapter: archive.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6924) · [7zFile.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-85) · [LMX adapter: archive.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6924)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e5c38d8c75813511).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6939)

  **Call shape [`FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6939):**

  ```lm2
  archive\lzma_sdk\FileSeqInStream_CreateVTable(input_p)
  ```

  **C implementation:** [7zFile.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-399)

  Source: [7zFile.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-67) · [LMX adapter: archive.lm2:6934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6934) · [7zFile.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-65) · [LMX adapter: archive.lm2:6934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6934)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ba03e4c3ec966d20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7325)

  **Call shape [`File_Close`](../../docs/core_catalog/bindings/archive.lm2#L7325):**

  ```lm2
  archive\lzma_sdk\File_Close(input_p)
  ```

  **C implementation:** [7zFile.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-115)

  Source: [7zFile.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-46) · [LMX adapter: archive.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7320)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bfcf00c1bb1e0d60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7337)

  ReadFile and WriteFile functions in Windows have BUG: If you Read or Write 64MB or more (probably min_failure_size = 64MB - 32KB + 1) from/to Network file, it returns ERROR_NO_SYSTEM_RESOURCES (Insufficient system resources exist to complete the requested service). Probably in some version of Windows there are problems with other sizes: for 32 MB (maybe also for 16 MB). And message can be "Network connection was lost"

  **Call shape [`File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7337):**

  ```lm2
  archive\lzma_sdk\File_Construct(input_p)
  ```

  **C implementation:** [7zFile.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-40)

  Source: [7zFile.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-26) · [7zFile.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-37) · [LMX adapter: archive.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7329)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cef4c69fcb86a3ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5851)

  **Call shape [`File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5851):**

  ```lm2
  archive\lzma_sdk\File_GetLength(input_p input_length)
  ```

  <a id="worked-capi_1c281f14de85fefe"></a>
  **LMX example · `File_GetLength`**

  Collect the inputs of `File_GetLength` in one method description.

  ```lm2
  ReadFileGetLength:
      @archive\lzma_sdk\CSzFile: p
      @archive\lzma_sdk\UInt64: length
      return: archive\lzma_sdk\WRes
      run:
          return: archive\lzma_sdk\File_GetLength(p length)
  ```

  Calling `run` yields a `WRes` value that another method of the same input type can receive.

  **C implementation:** [7zFile.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-344)

  Source: [7zFile.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-55) · [LMX adapter: archive.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5844)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1c281f14de85fefe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5866)

  reads max(*size, remain file's size) bytes

  **Call shape [`File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5866):**

  ```lm2
  archive\lzma_sdk\File_Read(input_p input_data input_size)
  ```

  **C implementation:** [7zFile.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-155)

  Source: [7zFile.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-48) · [LMX adapter: archive.lm2:5856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5856) · [7zFile.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-49) · [LMX adapter: archive.lm2:5856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5856)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_88b7ec68c55a7bc7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5839)

  **Call shape [`File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L5839):**

  ```lm2
  archive\lzma_sdk\File_Seek(input_p input_pos input_origin)
  ```

  **C implementation:** [7zFile.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-283)

  Source: [7zFile.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-54) · [LMX adapter: archive.lm2:5830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5830)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8adcec46ac4d9fed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5825)

  writes *size bytes

  **Call shape [`File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5825):**

  ```lm2
  archive\lzma_sdk\File_Write(input_p input_data input_size)
  ```

  **C implementation:** [7zFile.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-221)

  Source: [7zFile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-51) · [LMX adapter: archive.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5815) · [7zFile.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-52) · [LMX adapter: archive.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5815)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2ac31661116890ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5804)

  **Call shape [`InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5804):**

  ```lm2
  archive\lzma_sdk\InFile_Open(input_p input_name)
  ```

  **C implementation:** [7zFile.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-86)

  Source: [7zFile.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-39) · [LMX adapter: archive.lm2:5797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5797)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9230b9fb3288f6ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5878)

  **Call shape [`InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5878):**

  ```lm2
  archive\lzma_sdk\InFile_OpenW(input_p input_name)
  ```

  **C implementation:** [7zFile.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-111)

  Source: [7zFile.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-43) · [LMX adapter: archive.lm2:5871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5871)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b9e19c1fd3036a0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4588)

  **Call shape [`LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L4588):**

  ```lm2
  archive\lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
  ```

  **C implementation:** [7zStream.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-67)

  Source: [7zTypes.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-402) · [LMX adapter: archive.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4578)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_601d0a1570807f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4602)

  **Call shape [`LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L4602):**

  ```lm2
  archive\lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
  ```

  **C implementation:** [7zStream.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-91)

  Source: [7zTypes.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-407) · [LMX adapter: archive.lm2:4593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4593)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5d8f69b62c82dc20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4619)

  reads via ILookInStream::Read

  **Call shape [`LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L4619):**

  ```lm2
  archive\lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
  ```

  **C implementation:** [7zStream.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-77)

  Source: [7zTypes.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-405) · [LMX adapter: archive.lm2:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4607) · [7zTypes.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-406) · [LMX adapter: archive.lm2:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4607)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_56f634c61f74c9bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4573)

  **Call shape [`LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4573):**

  ```lm2
  archive\lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
  ```

  **C implementation:** [7zStream.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-61)

  Source: [7zTypes.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-403) · [LMX adapter: archive.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4566)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_abcac241f253cb48).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5810)

  **Call shape [`OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5810):**

  ```lm2
  archive\lzma_sdk\OutFile_Open(input_p input_name)
  ```

  **C implementation:** [7zFile.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-88)

  Source: [7zFile.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-40) · [LMX adapter: archive.lm2:5797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5797)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bb3fcdeabc8cc937).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5884)

  **Call shape [`OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5884):**

  ```lm2
  archive\lzma_sdk\OutFile_OpenW(input_p input_name)
  ```

  **C implementation:** [7zFile.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=en#line-112)

  Source: [7zFile.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.h&lang=en#line-44) · [LMX adapter: archive.lm2:5871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5871)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_28118bd0c223b982).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4633)

  SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size); SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType);

  **Call shape [`SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L4633):**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType)
  {
  while (size != 0)
  {
  size_t processed = size;
  RINOK(ISeqInStream_Read(stream, buf, &processed))
  if (processed == 0)
  return errorType;
  buf = (void *)((Byte *)buf + processed);
  size -= processed;
  }
  return SZ_OK;
  }

  SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size)
  {
  return SeqInStream_Read2(stream, buf, size, SZ_ERROR_INPUT_EOF);
  }

  </details>

  **C implementation:** [7zStream.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-52)

  Source: [7zStream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-30) · [7zTypes.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-353) · [LMX adapter: archive.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4624)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3af223889aafd1b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4649)

  try to read as much as avail in stream and limited by (*processedSize)

  **Call shape [`SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L4649):**

  ```lm2
  archive\lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  7zStream.c -- 7z Stream functions
  2023-04-02 : Igor Pavlov : Public domain

  </details>

  **C implementation:** [7zStream.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-11)

  Source: [7zStream.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-1) · [7zTypes.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-350) · [LMX adapter: archive.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4638)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e604efaf8baf89a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12174)

  Return the error message for the last error which occurred on file. If errnum is not NULL, *errnum is set to zlib error number. If an error occurred in the file system and not in the compression library, *errnum is set to Z_ERRNO and the application may consult errno to get the exact error code. The error is reported by gzerror() as soon as it is detected, which may be before all of the data read prior to the error has been returned.

  **Call shape [`gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12174):**

  ```lm2
  archive\zlib\gzclearerr(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must not modify the returned string.  Future calls to
  this function may invalidate the previously returned string.  If file is
  closed, then the string previously returned by gzerror will no longer be
  available.

  gzerror() should be used to distinguish errors from end-of-file for those
  functions above that do not distinguish those cases in their return values.

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-535)

  Source: [gzlib.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-534) · [zlib.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1785) · [LMX adapter: archive.lm2:12166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12166)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1810fb9c7e729028).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzclose`](../../docs/core_catalog/bindings/archive.lm2#L12114)

  Return true (1) if file is being copied directly while reading, or false (0) if file is a gzip stream being decompressed.

  **Call shape [`gzclose`](../../docs/core_catalog/bindings/archive.lm2#L12114):**

  ```lm2
  archive\zlib\gzclose(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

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

  </details>

  **C implementation:** [gzclose.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=en#line-11)

  Source: [gzclose.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzclose.c&lang=en#line-8) · [zlib.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1736) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6d54667e67cd07d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L12122)

  Flush all pending output for file, if necessary, close file and deallocate the (de)compression state. Note that once file is closed, you cannot call gzerror with file, since its structures have been deallocated. gzclose must not be called more than once on the same file, just as free must not be called more than once on the same allocation.

  **Call shape [`gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L12122):**

  ```lm2
  archive\zlib\gzclose_r(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gzclose will return Z_STREAM_ERROR if file is not valid, Z_ERRNO on a
  file operation error, Z_MEM_ERROR if out of memory, Z_BUF_ERROR if the
  last read ended in the middle of a gzip stream, or Z_OK on success.

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-704)

  Source: [gzread.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-703) · [zlib.h:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1760) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_79a3d1a6a6c1cc3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L12128)

  -- see zlib.h --

  **Call shape [`gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L12128):**

  ```lm2
  archive\zlib\gzclose_w(input_file)
  ```

  **C implementation:** [gzwrite.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-702)

  Source: [gzwrite.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-701) · [zlib.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1773) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_031f6828d460df24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12143)

  ZEXTERN z_off_t ZEXPORT gzoffset(gzFile file);

  **Call shape [`gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12143):**

  ```lm2
  archive\zlib\gzeof(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the current compressed (actual) read or write offset of file.  This
  offset includes the count of bytes that precede the gzip stream, for example
  when appending or when using gzdopen() for reading.  When reading, the
  offset does not include as yet unused buffered input.  This information can
  be used for a progress indicator.  On error, gzoffset() returns -1.

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-502)

  Source: [gzlib.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-501) · [zlib.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1710) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_170b26f56b8111e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12281)

  Push c back onto the stream for file to be read as the first character on the next read. At least one character of push-back is always allowed. gzungetc() returns the character pushed, or -1 on failure. gzungetc() will fail if c is -1, and may fail if a character has been pushed but not read yet. If gzungetc is used immediately after gzopen or gzdopen, at least the output buffer size of pushed characters is allowed. (See gzbuffer above.) The pushed character will be discarded if the stream is repositioned with gzseek() or gzrewind().

  **Call shape [`gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12281):**

  ```lm2
  archive\zlib\gzflush(input_file input_flush)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gzungetc(-1, file) will force any pending seek to execute. Then gztell()
  will report the position, even if the requested seek reached end of file.
  This can be used to determine the number of uncompressed bytes in a gzip
  file without having to read it into a buffer.

  -- see zlib.h --

  </details>

  **C implementation:** [gzwrite.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-638)

  Source: [gzwrite.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-637) · [zlib.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1638) · [LMX adapter: archive.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_39c9b673b8c6afb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12150)

  Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.

  **Call shape [`gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12150):**

  ```lm2
  archive\zlib\gzgetc(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-515)

  Source: [gzread.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-509) · [zlib.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1615) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_be5fc5f0501c8383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12156)

  backward compatibility

  **Call shape [`gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12156):**

  ```lm2
  archive\zlib\gzgetc_(input_file)
  ```

  **C implementation:** [gzread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-546)

  Source: [zlib.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1971) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d9c28913cbc51c6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzopen`](../../docs/core_catalog/bindings/archive.lm2#L12041)

  -- see zlib.h --

  **Call shape [`gzopen`](../../docs/core_catalog/bindings/archive.lm2#L12041):**

  ```lm2
  archive\zlib\gzopen(input_arg1 input_arg2)
  ```

  **C implementation:** [gzlib.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-293)

  Source: [gzlib.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-292) · [zlib.h:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2026) · [LMX adapter: archive.lm2:12033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12033)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_17cd3a7d21342928).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L12050)

  provide 64-bit offset functions if _LARGEFILE64_SOURCE defined, and/or change the regular functions to 64 bits if _FILE_OFFSET_BITS is 64 (if both are true, the application gets the *64 functions, and the regular functions are changed to 64 bits) -- in case these are set on systems without large file support, _LFS64_LARGEFILE must also be true, except on native Windows, where 64-bit offsets are always available

  **Call shape [`gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L12050):**

  ```lm2
  archive\zlib\gzopen64(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-298)

  Source: [gzlib.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-297) · [zlib.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1981) · [LMX adapter: archive.lm2:12033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12033)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_51bf3d064f33db40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12218)

  -- see zlib.h --

  **Call shape [`gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12218):**

  ```lm2
  archive\zlib\gzopen_w(input_path input_mode)
  ```

  **C implementation:** [gzlib.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-321)

  Source: [gzlib.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-319) · [zlib.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2053) · [LMX adapter: archive.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_08c1d54b709ca484).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzprintf`](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082)

  Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types. If the library defines size_t, then z_size_t is identical to size_t. If not, then z_size_t is an unsigned integer type that can contain a pointer.

  **Call form `gzprintf`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  gzfwrite() returns the number of full items written of size size, or zero
  if there was an error.  If the multiplication of size and nitems overflows,
  i.e. the product does not fit in a z_size_t, then nothing is written, zero
  is returned, and the error state is set to Z_STREAM_ERROR.

  If writing a concurrently read file or a non-blocking file with size != 1,
  a partial item could be written, with no way of knowing how much of it was
  not written, resulting in data loss.  In that case, use size == 1 or
  gzwrite() instead.

  </details>

  **C implementation:** [gzwrite.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-513)

  Source: [zlib.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1538) · [LMX description: base_zlib.lmx:116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_zlib.lmx&lang=en#line-116) · [zlib.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1556) · [LMX description: base_zlib.lmx:116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_zlib.lmx&lang=en#line-116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b87b4f410281082).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12265)

  Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered. If any characters are read or if len is one, the string is terminated with a null character. If no characters are read due to an end-of-file or len is less than one, then the buffer is left untouched.

  **Call shape [`gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12265):**

  ```lm2
  archive\zlib\gzputc(input_file input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gzgets returns buf which is a null-terminated string, or it returns NULL
  for end-of-file or in case of error. If some data was read before an error,
  then that data is returned until exhausted, after which the next call will
  return NULL to signal the error.

  gzgets can be used on a file being concurrently written, and on a non-
  blocking device, both as for gzread(). However lines may be broken in the
  middle, leaving it up to the application to reassemble them as needed.

  -- see zlib.h --

  </details>

  **C implementation:** [gzwrite.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-322)

  Source: [gzwrite.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-321) · [zlib.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1596) · [LMX adapter: archive.lm2:12254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_3d5b0067bcb615e0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12234)

  Convert, format, compress, and write the arguments (...) to file under control of the string format, as in fprintf. gzprintf returns the number of uncompressed bytes actually written, or a negative zlib error code in case of error. The number of uncompressed bytes written is limited to 8191, or one less than the buffer size given to gzbuffer(). The caller should assure that this limit is not exceeded. If it is exceeded, then gzprintf() will return an error (0) with nothing written.

  **Call shape [`gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12234):**

  ```lm2
  archive\zlib\gzputs(input_file input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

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

  </details>

  **C implementation:** [gzwrite.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-365)

  Source: [gzwrite.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-364) · [zlib.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1560) · [LMX adapter: archive.lm2:12223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_35d590cff62f0579).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzread`](../../docs/core_catalog/bindings/archive.lm2#L12363)

  Dynamically update the compression level and strategy for file. See the description of deflateInit2 for the meaning of these parameters. Previously provided data is flushed before applying the parameter changes.

  **Call shape [`gzread`](../../docs/core_catalog/bindings/archive.lm2#L12363):**

  ```lm2
  archive\zlib\gzread(input_file input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gzsetparams returns Z_OK if success, Z_STREAM_ERROR if the file was not
  opened for writing, Z_ERRNO if there is an error writing the flushed data,
  or Z_MEM_ERROR if there is a memory allocation error.

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-425)

  Source: [gzread.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-424) · [zlib.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1450) · [LMX adapter: archive.lm2:12352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7dbf06d55aafa756).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12411)

  -- see zlib.h --

  **Call shape [`gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12411):**

  ```lm2
  archive\zlib\gzseek(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [gzlib.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-442)

  Source: [gzlib.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-441) · [zlib.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2027) · [LMX adapter: archive.lm2:12401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_87e00f770687a721).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12396)

  -- see zlib.h --

  **Call shape [`gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12396):**

  ```lm2
  archive\zlib\gzseek64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [gzlib.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-372)

  Source: [gzlib.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-371) · [zlib.h:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1990) · [LMX adapter: archive.lm2:12386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12386)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0b19132193476a02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gztell`](../../docs/core_catalog/bindings/archive.lm2#L12103)

  -- see zlib.h --

  **Call shape [`gztell`](../../docs/core_catalog/bindings/archive.lm2#L12103):**

  ```lm2
  archive\zlib\gztell(input_arg1)
  ```

  **C implementation:** [gzlib.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-465)

  Source: [gzlib.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-464) · [zlib.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2028) · [LMX adapter: archive.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12091)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_298564dd244a2d0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gztell64`](../../docs/core_catalog/bindings/archive.lm2#L12087)

  -- see zlib.h --

  **Call shape [`gztell64`](../../docs/core_catalog/bindings/archive.lm2#L12087):**

  ```lm2
  archive\zlib\gztell64(input_arg1)
  ```

  **C implementation:** [gzlib.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-450)

  Source: [gzlib.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-449) · [zlib.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1991) · [LMX adapter: archive.lm2:12075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12075)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d7b505a2f7facb20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12381)

  Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does. This duplicates the interface of stdio's fread(), with size_t request and return types. If the library defines size_t, then z_size_t is identical to size_t. If not, then z_size_t is an unsigned integer type that can contain a pointer.

  **Call shape [`gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12381):**

  ```lm2
  archive\zlib\gzwrite(input_file input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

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

  </details>

  **C implementation:** [gzwrite.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-270)

  Source: [gzwrite.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-269) · [zlib.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1498) · [LMX adapter: archive.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_941515acb3004feb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11594)

  Same than zipOpenNewFileInZip4, except versionMadeBy : value for Version made by field flag : value for flag field (compression level info will be added)

  **Call shape [`zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11594):**

  ```lm2
  archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
  ```

  **C implementation:** [zip.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1628)

  Source: [zip.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-308) · [LMX adapter: archive.lm2:11583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11583) · [zip.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-315) · [LMX adapter: archive.lm2:11583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11583)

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

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5568)

  **Call shape [`Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5568):**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Source: [LzFind.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-150) · [LMX adapter: archive.lm2:5560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f66efaa964e1378f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5516)

  **Call shape [`Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5516):**

  ```lm2
  archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Source: [LzFind.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-153) · [LMX adapter: archive.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5510)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f5de13fc57269c4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5197)

  **Call shape [`Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L5197):**

  ```lm2
  archive\lzma_sdk\Buf_Create(input_p input_size input_alloc)
  ```

  **C implementation:** [7zBuf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-14)

  Source: [7zBuf.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-18) · [LMX adapter: archive.lm2:5188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5188) · [7zBuf.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-15) · [LMX adapter: archive.lm2:5188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5188)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0c38f24d9a2682f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5183)

  **Call shape [`Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5183):**

  ```lm2
  archive\lzma_sdk\Buf_Free(input_p input_alloc)
  ```

  **C implementation:** [7zBuf.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-31)

  Source: [7zBuf.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-19) · [LMX adapter: archive.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5177) · [7zBuf.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-15) · [LMX adapter: archive.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5177)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1b70b6dc7a2d51c0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6841)

  7zBuf.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

  **Call shape [`Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L6841):**

  ```lm2
  archive\lzma_sdk\Buf_Init(input_p)
  ```

  **C implementation:** [7zBuf.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-8)

  Source: [7zBuf.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=en#line-1) · [7zBuf.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-17) · [LMX adapter: archive.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6836)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_63c5cf29c35b6006).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6879)

  7zBuf2.c -- Byte Buffer 2017-04-03 : Igor Pavlov : Public domain

  **Call shape [`DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6879):**

  ```lm2
  archive\lzma_sdk\DynBuf_Construct(input_p)
  ```

  **C implementation:** [7zBuf2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-10)

  Source: [7zBuf2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-1) · [7zBuf.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-28) · [LMX adapter: archive.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6874)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c48af674e304c716).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5208)

  **Call shape [`DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L5208):**

  ```lm2
  archive\lzma_sdk\DynBuf_Free(input_p input_alloc)
  ```

  **C implementation:** [7zBuf2.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-46)

  Source: [7zBuf.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-31) · [LMX adapter: archive.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5202) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5202)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_80f32b08facb9c83).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6884)

  **Call shape [`DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L6884):**

  ```lm2
  archive\lzma_sdk\DynBuf_SeekToBeg(input_p)
  ```

  **C implementation:** [7zBuf2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-17)

  Source: [7zBuf.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-29) · [LMX adapter: archive.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6874) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6874)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_14104f65dd6358ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5224)

  **Call shape [`DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L5224):**

  ```lm2
  archive\lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
  ```

  **C implementation:** [7zBuf2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=en#line-22)

  Source: [7zBuf.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-30) · [LMX adapter: archive.lm2:5213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5213) · [7zBuf.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.h&lang=en#line-26) · [LMX adapter: archive.lm2:5213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5213)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_98a720ba8fdfaefb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5575)

  **Call shape [`Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5575):**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
  ```

  Source: [LzFind.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-151) · [LMX adapter: archive.lm2:5560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5d5cb52426b75b50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5522)

  **Call shape [`Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L5522):**

  ```lm2
  archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
  ```

  Source: [LzFind.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-154) · [LMX adapter: archive.lm2:5510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5510)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3dc5590b434607c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1912)

  Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.

  **Result:** : number of bytes read, 0 at end of file, or an error code (can be tested using LZ4F_isError()).
  A file ending within a frame (truncated) is reported as an error (ERROR_io_read).
  After a decoding error (corrupted data), it keeps returning that error, until a backward LZ4F_seek().

  **Call shape [`LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1912):**

  ```lm2
  archive\lz4\LZ4F_read(input_lz4fRead input_buf input_size)
  ```

  **C implementation:** [lz4file.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-292)

  Source: [lz4file.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-74) · [LMX adapter: archive.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1898) · [lz4file.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-83) · [LMX adapter: archive.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1898)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_be6f4b92f91ba64e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2802)

  Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.

  **Call shape [`LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L2802):**

  ```lm2
  archive\lz4\LZ4F_readClose(input_lz4fRead)
  ```

  **C implementation:** [lz4file.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-448)

  Source: [lz4file.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-104) · [LMX adapter: archive.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2796) · [lz4file.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-108) · [LMX adapter: archive.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2796)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_67cb41926cdfbb18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2539)

  Opens an LZ4 file for reading. Note that the FILE* handle `fp` must be opened in binary mode.

  **Result:** LZ4F_OK_NoError on success, or error code on failure.
  Can be tested with LZ4F_isError().

  **Call shape [`LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2539):**

  ```lm2
  archive\lz4\LZ4F_readOpen(input_lz4fRead input_fp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Must be closed with LZ4F_readClose() when done.

  </details>

  **C implementation:** [lz4file.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-222)

  Source: [lz4file.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-51) · [LMX adapter: archive.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2528) · [lz4file.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-66) · [LMX adapter: archive.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2528)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_32e69b164d929bb7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2556)

  v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().

  **Call shape [`LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2556):**

  ```lm2
  archive\lz4\LZ4F_readOpen_advanced(input_lz4fRead input_fp input_customMem)
  ```

  **C implementation:** [lz4file.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-180)

  Source: [lz4file.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-68) · [LMX adapter: archive.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2544) · [lz4file.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-72) · [LMX adapter: archive.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2544)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_027bf0813a7a4eb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1893)

  v1.11.0+ Moves the reading position within decoded data, like fseek(). : SEEK_SET (from the beginning) or SEEK_CUR (from current position). SEEK_END is not supported. Seeking forward decodes and discards data up to the requested position. Seeking backward requires the FILE* to be seekable : decoding restarts from the closest preceding resume point, recorded automatically while reading : frame starts, and block starts within frames using independent blocks. Within frames using linked blocks, decoding restarts from the frame start : prefer independent blocks for files meant for random access.

  **Result:** : 0 on success, or an error code (can be tested using LZ4F_isError()).
  Seeking beyond the end of decoded data stops at the end, and returns an error.

  **Call shape [`LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1893):**

  ```lm2
  archive\lz4\LZ4F_seek(input_lz4fRead input_offset input_origin)
  ```

  **C implementation:** [lz4file.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-397)

  Source: [lz4file.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-85) · [LMX adapter: archive.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1878) · [lz4file.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-97) · [LMX adapter: archive.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_66bf90bcd786c72d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2913)

  v1.11.0+

  **Result:** : current reading position within decoded data.

  **Call shape [`LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L2913):**

  ```lm2
  archive\lz4\LZ4F_tell(input_lz4fRead)
  ```

  <a id="worked-capi_c34335bc4eeab175"></a>
  **LMX example · `LZ4F_tell`**

  Compare the result of `LZ4F_tell` with a reference value `expected` of the same type.

  ```lm2
  ulonglong: observed := archive\lz4\LZ4F_tell(lz4fRead)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [lz4file.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-443)

  Source: [lz4file.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-99) · [LMX adapter: archive.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2905) · [lz4file.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-102) · [LMX adapter: archive.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2905)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c34335bc4eeab175).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2217)

  Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.

  **Call shape [`LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L2217):**

  ```lm2
  archive\lz4\LZ4F_write(input_lz4fWrite input_buf input_size)
  ```

  **C implementation:** [lz4file.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-558)

  Source: [lz4file.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-136) · [LMX adapter: archive.lm2:2206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2206) · [lz4file.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-142) · [LMX adapter: archive.lm2:2206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2206)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f695ee67bdc6b0ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2857)

  Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.

  **Result:** LZ4F_OK_NoError on success, or error code on failure,
  including one from a previous LZ4F_write() : the frame is then incomplete.
  Resources are released in all cases.

  **Call shape [`LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2857):**

  ```lm2
  archive\lz4\LZ4F_writeClose(input_lz4fWrite)
  ```

  **C implementation:** [lz4file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-593)

  Source: [lz4file.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-144) · [LMX adapter: archive.lm2:2849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2849) · [lz4file.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-151) · [LMX adapter: archive.lm2:2849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2849)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_ca77e4e57f45a637).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2575)

  Opens an LZ4 file for writing. Note that the FILE* handle `fp` must be opened in write binary mode.

  **Result:** LZ4F_OK_NoError on success, or error code on failure.
  Can be tested with LZ4F_isError().

  **Call shape [`LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2575):**

  ```lm2
  archive\lz4\LZ4F_writeOpen(input_lz4fWrite input_fp input_prefsPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Must be closed with LZ4F_writeClose() when done.

  </details>

  **C implementation:** [lz4file.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-553)

  Source: [lz4file.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-112) · [LMX adapter: archive.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2561) · [lz4file.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-127) · [LMX adapter: archive.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2561)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_9f7c9d1543b4b367).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2595)

  v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().

  **Call shape [`LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L2595):**

  ```lm2
  archive\lz4\LZ4F_writeOpen_advanced(input_lz4fWrite input_fp input_prefsPtr input_customMem)
  ```

  **C implementation:** [lz4file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=en#line-497)

  Source: [lz4file.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-129) · [LMX adapter: archive.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2580) · [lz4file.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.h&lang=en#line-133) · [LMX adapter: archive.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2580)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_01133ac1c3853fb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5236)

  **Call shape [`LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5236):**

  ```lm2
  archive\lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
  ```

  **C implementation:** [7zStream.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-167)

  Source: [7zTypes.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-423) · [LMX adapter: archive.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5229) · [7zTypes.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-421) · [LMX adapter: archive.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5229)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e185c0c5cb4c4dcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5665)

  void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

  **Call shape [`Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5665):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
  ```

  Source: [Ppmd7.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-176) · [LMX adapter: archive.lm2:5656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5656) · [Ppmd7.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-177) · [LMX adapter: archive.lm2:5656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5656)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cffad1c5bc3d1803).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7230)

  **Call shape [`Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7230):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
  ```

  Source: [Ppmd7.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-175) · [LMX adapter: archive.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7a7443e8c6e09c65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7235)

  **Call shape [`Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L7235):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
  ```

  Source: [Ppmd7.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-174) · [LMX adapter: archive.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_dc4661165c5a4a2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7263)

  **Call shape [`SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7263):**

  ```lm2
  archive\lzma_sdk\SecToLook_CreateVTable(input_p)
  ```

  **C implementation:** [7zStream.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-185)

  Source: [7zTypes.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-434) · [LMX adapter: archive.lm2:7259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7259) · [7zTypes.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-432) · [LMX adapter: archive.lm2:7259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7259)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c83bc8c5436dd03e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7272)

  **Call shape [`SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7272):**

  ```lm2
  archive\lzma_sdk\SecToRead_CreateVTable(input_p)
  ```

  **C implementation:** [7zStream.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=en#line-196)

  Source: [7zTypes.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-444) · [LMX adapter: archive.lm2:7268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7268) · [7zTypes.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zTypes.h&lang=en#line-442) · [LMX adapter: archive.lm2:7268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7268)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6c3761bb2a237aab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4707)

  7zAlloc.h -- Allocation functions 2023-03-04 : Igor Pavlov : Public domain

  **Call shape [`SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L4707):**

  ```lm2
  archive\lzma_sdk\SzAlloc(input_p input_size)
  ```

  **C implementation:** [7zAlloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-38)

  Source: [7zAlloc.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-1) · [LMX adapter: archive.lm2:4699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4699) · [7zAlloc.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-11) · [LMX adapter: archive.lm2:4699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4699)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_46dd6a691edb7b39).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4695)

  **Call shape [`SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L4695):**

  ```lm2
  archive\lzma_sdk\SzAllocTemp(input_p input_size)
  ```

  **C implementation:** [7zAlloc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-59)

  Source: [7zAlloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-14) · [LMX adapter: archive.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4688)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a8513a999a59f4c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4677)

  **Call shape [`SzFree`](../../docs/core_catalog/bindings/archive.lm2#L4677):**

  ```lm2
  archive\lzma_sdk\SzFree(input_p input_address)
  ```

  **C implementation:** [7zAlloc.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-49)

  Source: [7zAlloc.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-12) · [LMX adapter: archive.lm2:4671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4671)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0fde5807fe2e6492).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4683)

  **Call shape [`SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L4683):**

  ```lm2
  archive\lzma_sdk\SzFreeTemp(input_p input_address)
  ```

  **C implementation:** [7zAlloc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=en#line-75)

  Source: [7zAlloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.h&lang=en#line-15) · [LMX adapter: archive.lm2:4671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4671)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6380116b057a9c7a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L5896)

  **Call shape [`SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L5896):**

  ```lm2
  archive\lzma_sdk\SzGetNextFolderItem(input_f input_sd)
  ```

  **C implementation:** [7zArcIn.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-424)

  Source: [7z.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-54) · [LMX adapter: archive.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5889) · [7z.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-51) · [LMX adapter: archive.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5889)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b7c78653b4b87f51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11619)

  **Call shape [`fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11619):**

  ```lm2
  archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
  ```

  **C implementation:** [ioapi.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-222)

  Source: [ioapi.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-149) · [LMX adapter: archive.lm2:11614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11614)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_f85d4a1843b7361c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11629)

  **Call shape [`fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11629):**

  ```lm2
  archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
  ```

  **C implementation:** [ioapi.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-211)

  Source: [ioapi.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-150) · [LMX adapter: archive.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11624)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_36a8aa57a3417ebf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10963)

  **Call shape [`fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L10963):**

  ```lm2
  archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
  ```

  **C implementation:** [ioapi.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-66)

  Source: [ioapi.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-173) · [LMX adapter: archive.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10956)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_9bd14a0bfea4b759).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8362)

  strategy may be either MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, or MZ_FIXED

  **Call shape [`tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8362):**

  ```lm2
  archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  level may actually range from [0,10] (10 is a "hidden" max level, where we want a bit more compression and it's fine if throughput to fall off a cliff on some files).

  </details>

  **C implementation:** [miniz_tdef.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1462)

  Source: [miniz_tdef.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1461) · [miniz_tdef.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-184) · [LMX adapter: archive.lm2:8350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8350)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fe101b284fd175d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:185 (miniz: tdefl_create_comp_flags_from_zip_params)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-185) · [LMX adapter: archive.lm2:8350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8350)

- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8488)

  **Call shape [`tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8488):**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
  ```

  **C implementation:** [miniz_tdef.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1573)

  Source: [miniz_tdef.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-73) · [LMX adapter: archive.lm2:8475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8475)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8874763e3c9bfeae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:73 (miniz: tdefl_write_image_to_png_file_in_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-73) · [LMX adapter: archive.lm2:8475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8475)

- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8512)

  The caller must mz_free() the returned heap block (which will typically be larger than *pLen_out) when it's no longer needed.

  **Call shape [`tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8512):**

  ```lm2
  archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Simple PNG writer function by Alex Evans, 2011. Released into the public domain: https://gist.github.com/908299, more context at
  http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.
  This is actually a modification of Alex's original code so PNG files generated by this function pass pngcheck.

  </details>

  **C implementation:** [miniz_tdef.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1490)

  Source: [miniz_tdef.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1487) · [miniz_tdef.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-71) · [LMX adapter: archive.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8493)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cb266e447308f882).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:72 (miniz: tdefl_write_image_to_png_file_in_memory_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-72) · [LMX adapter: archive.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8493)

- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11268)

  Return 0 if name is not in the central directory so far, 1 if it is, -1 if the central directory is invalid, -2 if out of memory, or ZIP_PARAMERROR if file is NULL.

  **Call shape [`zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L11268):**

  ```lm2
  archive\minizip\zipAlreadyThere(input_file input_name)
  ```

  **C implementation:** [zip.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-470)

  Source: [zip.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-467) · [zip.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-335) · [LMX adapter: archive.lm2:11259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11259)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_117b749d313fa3eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11255)

  Close the current file in the zipfile, for file opened with parameter raw=1 in zipOpenNewFileInZip2 uncompressed_size and crc32 are value for the uncompressed size

  **Call shape [`zipClose`](../../docs/core_catalog/bindings/archive.lm2#L11255):**

  ```lm2
  archive\minizip\zipClose(input_file input_global_comment)
  ```

  **C implementation:** [zip.c:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2107)

  Source: [zip.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-341) · [LMX adapter: archive.lm2:11246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11246) · [zip.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-347) · [LMX adapter: archive.lm2:11246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11246)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_b6ce2a1878178583).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11856)

  Write data in the zipfile

  **Call shape [`zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11856):**

  ```lm2
  archive\minizip\zipCloseFileInZip(input_file)
  ```

  **C implementation:** [zip.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1979)

  Source: [zip.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-318) · [LMX adapter: archive.lm2:11850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11850) · [zip.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-322) · [LMX adapter: archive.lm2:11850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11850)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_ba5531c475088d1b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11609)

  Close the current file in the zipfile

  **Call shape [`zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11609):**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
  ```

  **C implementation:** [zip.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1729)

  Source: [zip.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-323) · [LMX adapter: archive.lm2:11599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11599) · [zip.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-327) · [LMX adapter: archive.lm2:11599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11599)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_33523d0cb3332d3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11241)

  **Call shape [`zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11241):**

  ```lm2
  archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
  ```

  **C implementation:** [zip.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1733)

  Source: [zip.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-331) · [LMX adapter: archive.lm2:11231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11231)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_cbfb00ff16015f23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10783)

  **Call shape [`zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L10783):**

  ```lm2
  archive\minizip\zipOpen(input_pathname input_append)
  ```

  **C implementation:** [zip.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1131)

  Source: [zip.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-117) · [LMX adapter: archive.lm2:10775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10775)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1cd9d54730ac100a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10804)

  Note : there is no delete function into a zipfile. If you want delete file into a zipfile, you must open a zipfile, and create another Of course, you can use RAW reading and writing to copy the file you did not want delete

  **Call shape [`zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L10804):**

  ```lm2
  archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  **C implementation:** [zip.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1104)

  Source: [zip.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-133) · [LMX adapter: archive.lm2:10788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10788) · [zip.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-138) · [LMX adapter: archive.lm2:10788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10788)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_e6d33797337cf63e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10873)

  **Call shape [`zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L10873):**

  ```lm2
  archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
  ```

  **C implementation:** [zip.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1115)

  Source: [zip.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-143) · [LMX adapter: archive.lm2:10858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10858)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_178e1f0e96ece663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10853)

  **Call shape [`zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L10853):**

  ```lm2
  archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
  ```

  **C implementation:** [zip.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1030)

  Source: [zip.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-148) · [LMX adapter: archive.lm2:10838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10838)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_f83ead02103c95db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10833)

  **Call shape [`zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L10833):**

  ```lm2
  archive\minizip\zipOpen64(input_pathname input_append)
  ```

  **C implementation:** [zip.c:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1135)

  Source: [zip.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-118) · [LMX adapter: archive.lm2:10824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10824)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_88278fe620d004fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10903)

  Close the zipfile

  **Call shape [`zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L10903):**

  ```lm2
  archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
  ```

  **C implementation:** [zip.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2177)

  Source: [zip.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-349) · [LMX adapter: archive.lm2:10893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10893) · [zip.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-354) · [LMX adapter: archive.lm2:10893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10893)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_23b4d34b529f338e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
