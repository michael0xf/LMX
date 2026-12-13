# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_libspng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L66377) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70523) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_olive.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71975) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |

<a id="purpose-metadata"></a>
## Metadata and file chunks

Metadata describes the image and its representation: text, color profiles, transparency and PNG chunks. Chunk operations read or construct an individual file component; pixel decoding is a separate step.

For example, a PNG caption lives in a text chunk, separately from its pixels. Find or create the text entry, then save the image with the updated metadata.

<a id="family-metadata-chunks"></a>
### PNG chunks and integrity checks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state` | PNG context or metadata description being read or modified. |
| `chunk`, `chunks`, `n_chunks`, `type`, `length`, `chunk_size`, `data`, `cache_size`, `out`, `outsize`, `in`, `insize`, `pos`, `end` | PNG chunk type/content, counts, sizes and buffer bounds. CRC is computed for the selected chunk data. |

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L70659)

  0: it's one of the critical chunk types, 1: it's an ancillary chunk (see PNG standard)

  **Call shape [`lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L70659):**

  ```lm2
  image\lodepng\lodepng_chunk_ancillary(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2755)

  Source: [lodepng.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1057) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653) · [lodepng.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1058) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_20d0bd0545563b5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1058 (lodepng: lodepng_chunk_ancillary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1058) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653)

- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L71003)

  Appends chunk to the data in out. The given chunk should already have its chunk header. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

  **Call shape [`lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L71003):**

  ```lm2
  image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2842)

  Source: [lodepng.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1094) · [LMX adapter: image.lm2:70992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70992) · [lodepng.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1099) · [LMX adapter: image.lm2:70992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70992)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_95c30cd6def3ade7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1099 (lodepng: lodepng_chunk_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1099) · [LMX adapter: image.lm2:70992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70992)

- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L70681)

  returns 0 if the crc is correct, 1 if it's incorrect (0 for OK as usual!)

  **Call shape [`lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L70681):**

  ```lm2
  image\lodepng\lodepng_chunk_check_crc(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2781)

  Source: [lodepng.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1070) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675) · [lodepng.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1071) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_857fc7f65c859625).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1071 (lodepng: lodepng_chunk_check_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1071) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675)

- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L71161)

  Appends new chunk to out. The chunk to append is given by giving its length, type and data separately. The type is a 4-letter string. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

  **Call shape [`lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L71161):**

  ```lm2
  image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2905)

  Source: [lodepng.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1101) · [LMX adapter: image.lm2:71145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71145) · [lodepng.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1107) · [LMX adapter: image.lm2:71145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71145)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4e58c8b740030ae3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1107 (lodepng: lodepng_chunk_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1107) · [LMX adapter: image.lm2:71145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71145)

- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L71553)

  get pointer to the data of the chunk, where the input points to the header of the chunk

  **Call shape [`lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L71553):**

  ```lm2
  image\lodepng\lodepng_chunk_data(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2773)

  Source: [lodepng.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1066) · [LMX adapter: image.lm2:71547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71547) · [lodepng.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1067) · [LMX adapter: image.lm2:71547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_19309b1e0b661c57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1067 (lodepng: lodepng_chunk_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1067) · [LMX adapter: image.lm2:71547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71547)

- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L70639)

  **Call shape [`lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L70639):**

  ```lm2
  image\lodepng\lodepng_chunk_data_const(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2777)

  Source: [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:70634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70634) · [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:70634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70634)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_3a4f49f323c571e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1068 (lodepng: lodepng_chunk_data_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:70634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70634)

- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L71318)

  Finds the first chunk with the given type in the range [chunk, end), or returns NULL if not found.

  **Call shape [`lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L71318):**

  ```lm2
  image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2826)

  Source: [lodepng.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1090) · [LMX adapter: image.lm2:71309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71309) · [lodepng.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1091) · [LMX adapter: image.lm2:71309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71309)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_856195355132512f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1091 (lodepng: lodepng_chunk_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1091) · [LMX adapter: image.lm2:71309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71309)

- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L70785)

  **Call shape [`lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L70785):**

  ```lm2
  image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2834)

  Source: [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:70777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70777) · [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:70777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70777)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_837546cb5e998ca2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1092 (lodepng: lodepng_chunk_find_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:70777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70777)

- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L71576)

  generates the correct CRC from the data and puts it in the last 4 bytes of the chunk

  **Call shape [`lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L71576):**

  ```lm2
  image\lodepng\lodepng_chunk_generate_crc(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2790)

  Source: [lodepng.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1073) · [LMX adapter: image.lm2:71571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71571) · [lodepng.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1074) · [LMX adapter: image.lm2:71571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71571)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b62d3d83e03e107f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1074 (lodepng: lodepng_chunk_generate_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1074) · [LMX adapter: image.lm2:71571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71571)

- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L70688)

  Gets the length of the data of the chunk. Total chunk length has 12 bytes more. There must be at least 4 bytes to read from. If the result value is too large, it may be corrupt data.

  **Call shape [`lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L70688):**

  ```lm2
  image\lodepng\lodepng_chunk_length(input_chunk)
  ```

  <a id="worked-capi_e2c04f972e478c6c"></a>
  **LMX example · `lodepng_chunk_length`**

  Compare the result of `lodepng_chunk_length` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := image\lodepng\lodepng_chunk_length(chunk)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation in original .cpp:** [lodepng.cpp:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2728)

  Source: [lodepng.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1044) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675) · [lodepng.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1049) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e2c04f972e478c6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1049 (lodepng: lodepng_chunk_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1049) · [LMX adapter: image.lm2:70675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70675)

- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L71567)

  Iterate to next chunks, allows iterating through all chunks of the PNG file.

  **Call shape [`lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L71567):**

  ```lm2
  image\lodepng\lodepng_chunk_next(input_chunk input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Iterate to next chunks, allows iterating through all chunks of the PNG file. Input must be at the beginning of a chunk (result of a previous lodepng_chunk_next call, or the 8th byte of a PNG file which always has the first chunk), or alternatively may point to the first byte of the PNG file (which is not a chunk but the magic header, the function will then skip over it and return the first real chunk). Will output pointer to the start of the next chunk, or at or beyond end of the file if there is no more chunk after this or possibly if the chunk is corrupt. Start this process at the 8th byte of the PNG file. In a non-corrupt PNG file, the last chunk should have name "IEND".

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2796)

  Source: [lodepng.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1076) · [LMX adapter: image.lm2:71557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71557) · [lodepng.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1087) · [LMX adapter: image.lm2:71557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_96866e22aa5c2733).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1087 (lodepng: lodepng_chunk_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1087) · [LMX adapter: image.lm2:71557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71557)

- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L70649)

  **Call shape [`lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L70649):**

  ```lm2
  image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2811)

  Source: [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:70643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70643) · [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:70643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70643)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e0aa9647e31e651e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1088 (lodepng: lodepng_chunk_next_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:70643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70643)

- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L70665)

  0: public, 1: private (see PNG standard)

  **Call shape [`lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L70665):**

  ```lm2
  image\lodepng\lodepng_chunk_private(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2759)

  Source: [lodepng.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1060) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653) · [lodepng.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1061) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_76cbdbdd9beda4de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1061 (lodepng: lodepng_chunk_private)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1061) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653)

- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L70671)

  0: the chunk is unsafe to copy, 1: the chunk is safe to copy (see PNG standard)

  **Call shape [`lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L70671):**

  ```lm2
  image\lodepng\lodepng_chunk_safetocopy(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2769)

  Source: [lodepng.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1063) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653) · [lodepng.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1064) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2ea9e4e2560964af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1064 (lodepng: lodepng_chunk_safetocopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1064) · [LMX adapter: image.lm2:70653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70653)

- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L70713)

  puts the 4-byte type in null terminated string

  **Call shape [`lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L70713):**

  ```lm2
  image\lodepng\lodepng_chunk_type(input_type input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2732)

  Source: [lodepng.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1051) · [LMX adapter: image.lm2:70706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70706) · [lodepng.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1052) · [LMX adapter: image.lm2:70706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70706)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c2c4ffb24c61c247).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1052 (lodepng: lodepng_chunk_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1052) · [LMX adapter: image.lm2:70706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70706)

- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L70772)

  check if the type is the given type

  **Call shape [`lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L70772):**

  ```lm2
  image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2738)

  Source: [lodepng.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1054) · [LMX adapter: image.lm2:70764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70764) · [lodepng.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1055) · [LMX adapter: image.lm2:70764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70764)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ebfc725fa75d230c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1055 (lodepng: lodepng_chunk_type_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1055) · [LMX adapter: image.lm2:70764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70764)

- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L70970)

  Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos).

  **Call shape [`lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L70970):**

  ```lm2
  image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos).

  Supports most metadata chunks from the PNG standard (gAMA, bKGD, tEXt, ...). Ignores unsupported, unknown, non-metadata or IHDR chunks (without error). Requirements: &in[pos] must point to start of a chunk, must use regular lodepng_inspect first since format of most other chunks depends on IHDR, and if there is a PLTE chunk, that one must be inspected before tRNS or bKGD.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:5252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5252)

  Source: [lodepng.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-998) · [LMX adapter: image.lm2:70956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70956) · [lodepng.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1010) · [LMX adapter: image.lm2:70956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70956)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_948828f91e37bfec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1010 (lodepng: lodepng_inspect_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1010) · [LMX adapter: image.lm2:70956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70956)

- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L66623)

  **Call shape [`spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L66623):**

  ```lm2
  image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **C implementation:** [spng.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5171)

  Source: [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:66615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66615) · [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:66615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66615)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_320bdd9d66326134).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:456 (libspng: spng_get_chunk_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:66615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66615)

- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L66958)

  **Call shape [`spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L66958):**

  ```lm2
  image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **C implementation:** [spng.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5565)

  Source: [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:66949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66949) · [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:66949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66949)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d605b95fb618cd95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:500 (libspng: spng_get_unknown_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:66949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66949)

- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67023)

  **Upstream usage excerpt:**

  ```c
  spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

  /* Set memory usage limits for storing standard and unknown chunks,
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  ```

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67023):**

  ```lm2
  image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **C implementation:** [spng.c:5160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5160)

  Source: [spng.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-455) · [LMX adapter: image.lm2:67015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67015) · [example.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c5cdda4b1ce8edfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:455 (libspng: spng_set_chunk_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-455) · [LMX adapter: image.lm2:67015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67015)

- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L66972)

  **Call shape [`spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L66972):**

  ```lm2
  image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **C implementation:** [spng.c:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5972)

  Source: [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:66963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66963) · [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:66963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66963)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b1772870dbe4b966).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:523 (libspng: spng_set_unknown_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:66963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66963)

<a id="family-metadata-text"></a>
### Text entries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info`, `color` | PNG context or metadata description being read or modified. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Text keys/entries, language and translated key; text-drawing operations instead take a string, font, canvas and position. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L70893)

  push back the 4 texts of 1 chunk at once

  **Call shape [`lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L70893):**

  ```lm2
  image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3293)

  Source: [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:70882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70882) · [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:70882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70882)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_26d5e7736706b048).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:783 (lodepng: lodepng_add_itext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:70882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70882)

- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L70877)

  push back both texts at once

  **Call shape [`lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L70877):**

  ```lm2
  image\lodepng\lodepng_add_text(input_info input_key input_str)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3215)

  Source: [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:70868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70868) · [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:70868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70868)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_8bb31ea405765036).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:780 (lodepng: lodepng_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:70868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70868)

- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L71456)

  use this to clear the itexts again after you filled them in

  **Call shape [`lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L71456):**

  ```lm2
  image\lodepng\lodepng_clear_itext(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3263)

  Source: [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439) · [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_750251b9d3ca687d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:785 (lodepng: lodepng_clear_itext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439)

- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L71462)

  use this to clear the texts again after you filled them in

  **Call shape [`lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L71462):**

  ```lm2
  image\lodepng\lodepng_clear_text(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3219)

  Source: [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439) · [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a4bb3a5e32ae5d04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:781 (lodepng: lodepng_clear_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439)

- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L71587)

  Returns an English description of the numerical error code.

  **Upstream usage excerpt:**

  ```c
    unsigned error;
    unsigned char* image = 0;
    unsigned width, height;

    error = lodepng_decode32_file(&image, &width, &height, filename);
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    /*use image here*/

    free(image);
  }

  /*
  ```

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L71587):**

  ```lm2
  image\lodepng\lodepng_error_text(input_code)
  ```

  <a id="worked-capi_239ae9440e2ecd14"></a>
  **LMX example · `lodepng_error_text`**

  Save the address returned by `lodepng_error_text` and check it before accessing the data.

  ```lm2
  const: @char: address := image\lodepng\lodepng_error_text(code)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation in original .cpp:** [lodepng.cpp:6926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6926)

  Source: [lodepng.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-307) · [LMX adapter: image.lm2:71581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71581) · [lodepng.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-308) · [LMX adapter: image.lm2:71581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71581)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_239ae9440e2ecd14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:308 (lodepng: lodepng_error_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-308) · [LMX adapter: image.lm2:71581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71581)

- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L72029)

  **Upstream usage excerpt:**

  ```c
              }
          }
      }

      size_t size = 8;
      olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

      return oc;
  }
  ```

  Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

  **Call shape [`olivec_text`](../../docs/core_catalog/bindings/image.lm2#L72029):**

  ```lm2
  image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
  ```

  **C implementation:** [olive.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-891)

  Source: [olive.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-433) · [dots3d.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=en#line-65)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_91dd8ebf683f2dd3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:433 (olive: olivec_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-433)

- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L66894)

  **Upstream usage excerpt:**

  ```c
  }

  uint32_t n_text = 0;
  struct spng_text *text = NULL;

  ret = spng_get_text(ctx, NULL, &n_text);

  if(ret == SPNG_ECHUNKAVAIL) /* No text chunks in file */
  {
      ret = 0;
      goto no_text;
  }

  ```

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L66894):**

  ```lm2
  image\libspng\spng_get_text(input_ctx input_text input_n_text)
  ```

  **C implementation:** [spng.c:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5476)

  Source: [spng.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-494) · [LMX adapter: image.lm2:66885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66885) · [example.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_85d86ee91fa46533).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:494 (libspng: spng_get_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-494) · [LMX adapter: image.lm2:66885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66885)

- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L66908)

  **Call shape [`spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L66908):**

  ```lm2
  image\libspng\spng_set_text(input_ctx input_text input_n_text)
  ```

  **C implementation:** [spng.c:5790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5790)

  Source: [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:66899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66899) · [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:66899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66899)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4bce1856987fa2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:517 (libspng: spng_set_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:66899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66899)

<a id="family-metadata-color"></a>
### Color profiles and transparency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx` | PNG context or metadata description being read or modified. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L66649)

  **Call shape [`spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L66649):**

  ```lm2
  image\libspng\spng_get_bkgd(input_ctx input_bkgd)
  ```

  <a id="worked-capi_6fb9848c8f91d4d8"></a>
  **LMX example · `spng_get_bkgd`**

  Compare the result of `spng_get_bkgd` with a reference value `expected` of the same type.

  ```lm2
  int: observed := image\libspng\spng_get_bkgd(ctx bkgd), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [spng.c:5508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5508)

  Source: [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:66642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66642) · [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:66642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_6fb9848c8f91d4d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:495 (libspng: spng_get_bkgd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:66642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66642)

- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L66667)

  **Call shape [`spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L66667):**

  ```lm2
  image\libspng\spng_get_chrm(input_ctx input_chrm)
  ```

  **C implementation:** [spng.c:5403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5403)

  Source: [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:66660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66660) · [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:66660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66660)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_deaede90f813cb30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:487 (libspng: spng_get_chrm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:66660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66660)

- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L66686)

  **Call shape [`spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L66686):**

  ```lm2
  image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
  ```

  **C implementation:** [spng.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5419)

  Source: [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:66678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66678) · [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:66678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66678)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d63205329bc59ec6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:488 (libspng: spng_get_chrm_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:66678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66678)

- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L66596)

  **Call shape [`spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L66596):**

  ```lm2
  image\libspng\spng_get_gama(input_ctx input_gamma)
  ```

  **C implementation:** [spng.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5428)

  Source: [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:66589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66589) · [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:66589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66589)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_eee11fabec716af0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:489 (libspng: spng_get_gama)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:66589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66589)

- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L66985)

  **Call shape [`spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L66985):**

  ```lm2
  image\libspng\spng_get_gama_int(input_ctx input_gama_int)
  ```

  **C implementation:** [spng.c:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5438)

  Source: [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:66977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66977) · [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:66977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66977)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b5d0a2e23610f60c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:490 (libspng: spng_get_gama_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:66977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66977)

- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L66741)

  **Call shape [`spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L66741):**

  ```lm2
  image\libspng\spng_get_iccp(input_ctx input_iccp)
  ```

  **C implementation:** [spng.c:5448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5448)

  Source: [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:66734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66734) · [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:66734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9cc24b9f62e4ac59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:491 (libspng: spng_get_iccp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:66734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66734)

- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L66797)

  **Call shape [`spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L66797):**

  ```lm2
  image\libspng\spng_get_phys(input_ctx input_phys)
  ```

  **C implementation:** [spng.c:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5526)

  Source: [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66790) · [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66790)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_517f16e65effa478).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:497 (libspng: spng_get_phys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66790)

- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L66846)

  **Call shape [`spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L66846):**

  ```lm2
  image\libspng\spng_get_sbit(input_ctx input_sbit)
  ```

  **C implementation:** [spng.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5457)

  Source: [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:66839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66839) · [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:66839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66839)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_f47f9d8011342bcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:492 (libspng: spng_get_sbit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:66839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66839)

- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L66866)

  **Call shape [`spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L66866):**

  ```lm2
  image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
  ```

  **C implementation:** [spng.c:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5535)

  Source: [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:66857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66857) · [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:66857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66857)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b2bc33c178583cec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:498 (libspng: spng_get_splt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:66857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66857)

- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L67010)

  **Call shape [`spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L67010):**

  ```lm2
  image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
  ```

  **C implementation:** [spng.c:5466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5466)

  Source: [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:67003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67003) · [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:67003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67003)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_5d4f8083ddb456a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:493 (libspng: spng_get_srgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:67003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67003)

- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L66938)

  **Call shape [`spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L66938):**

  ```lm2
  image\libspng\spng_get_trns(input_ctx input_trns)
  ```

  **C implementation:** [spng.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5394)

  Source: [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:66931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66931) · [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:66931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66931)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_63204cdff044708e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:486 (libspng: spng_get_trns)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:66931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66931)

- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L66655)

  **Call shape [`spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L66655):**

  ```lm2
  image\libspng\spng_set_bkgd(input_ctx input_bkgd)
  ```

  **C implementation:** [spng.c:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5870)

  Source: [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:66642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66642) · [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:66642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_20847bca5987fab3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:518 (libspng: spng_set_bkgd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:66642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66642)

- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L66673)

  **Call shape [`spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L66673):**

  ```lm2
  image\libspng\spng_set_chrm(input_ctx input_chrm)
  ```

  **C implementation:** [spng.c:5671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5671)

  Source: [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:66660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66660) · [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:66660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66660)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d165cf79c69697a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:510 (libspng: spng_set_chrm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:66660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66660)

- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L66693)

  **Call shape [`spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L66693):**

  ```lm2
  image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
  ```

  **C implementation:** [spng.c:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5696)

  Source: [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:66678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66678) · [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:66678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66678)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ea4af888dd2f8b7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:511 (libspng: spng_set_chrm_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:66678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66678)

- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L66477)

  **Call shape [`spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L66477):**

  ```lm2
  image\libspng\spng_set_gama(input_ctx input_gamma)
  ```

  **C implementation:** [spng.c:5710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5710)

  Source: [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:66470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66470) · [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:66470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66470)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_872c65ae304a9c91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:512 (libspng: spng_set_gama)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:66470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66470)

- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L67035)

  **Call shape [`spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L67035):**

  ```lm2
  image\libspng\spng_set_gama_int(input_ctx input_gamma)
  ```

  **C implementation:** [spng.c:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5727)

  Source: [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:67028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67028) · [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:67028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67028)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_76554bfab8ea74de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:513 (libspng: spng_set_gama_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:67028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67028)

- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L66747)

  **Call shape [`spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L66747):**

  ```lm2
  image\libspng\spng_set_iccp(input_ctx input_iccp)
  ```

  **C implementation:** [spng.c:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5742)

  Source: [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:66734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66734) · [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:66734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4ad1202d5dfc8748).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:514 (libspng: spng_set_iccp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:66734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66734)

- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L66803)

  **Call shape [`spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L66803):**

  ```lm2
  image\libspng\spng_set_phys(input_ctx input_phys)
  ```

  **C implementation:** [spng.c:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5914)

  Source: [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66790) · [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66790)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_bb795d9db1b20869).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:520 (libspng: spng_set_phys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:66790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66790)

- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L66852)

  **Call shape [`spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L66852):**

  ```lm2
  image\libspng\spng_set_sbit(input_ctx input_sbit)
  ```

  **C implementation:** [spng.c:5760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5760)

  Source: [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:66839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66839) · [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:66839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66839)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_8f430d3fee5d574c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:515 (libspng: spng_set_sbit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:66839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66839)

- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L66880)

  **Call shape [`spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L66880):**

  ```lm2
  image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
  ```

  **C implementation:** [spng.c:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5928)

  Source: [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:66871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66871) · [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:66871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66871)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4e4b724b67114884).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:521 (libspng: spng_set_splt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:66871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66871)

- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L67060)

  **Call shape [`spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L67060):**

  ```lm2
  image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
  ```

  **C implementation:** [spng.c:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5776)

  Source: [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:67053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67053) · [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:67053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67053)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_584d1d5b95625ef9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:516 (libspng: spng_set_srgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:67053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67053)

- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L66944)

  **Call shape [`spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L66944):**

  ```lm2
  image\libspng\spng_set_trns(input_ctx input_trns)
  ```

  **C implementation:** [spng.c:5639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5639)

  Source: [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:66931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66931) · [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:66931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66931)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_68a86cf2ff716256).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:509 (libspng: spng_set_trns)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:66931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66931)

<a id="family-metadata-fields"></a>
### Other image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info` | PNG context or metadata description being read or modified. |
| `hist`, `exif`, `exif_size`, `time` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L71444)

  use this to clear the exif metadata again after you filled it in

  **Call shape [`lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L71444):**

  ```lm2
  image\lodepng\lodepng_clear_exif(input_info)
  ```

  <a id="worked-capi_8e2df04a927711c7"></a>
  **LMX example · `lodepng_clear_exif`**

  Call `lodepng_clear_exif` only after a settings change.

  ```lm2
  if: settingsChanged
      image\lodepng\lodepng_clear_exif(info)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation in original .cpp:** [lodepng.cpp:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3351)

  Source: [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439) · [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_8e2df04a927711c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:793 (lodepng: lodepng_clear_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:71439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71439)

- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L70925)

  replaces if exists

  **Call shape [`lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L70925):**

  ```lm2
  image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3332)

  Source: [lodepng.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-791) · [LMX adapter: image.lm2:70915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70915) · [lodepng.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-792) · [LMX adapter: image.lm2:70915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70915)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a0534406bb2d535b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:792 (lodepng: lodepng_set_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-792) · [LMX adapter: image.lm2:70915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70915)

- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L66705)

  **Call shape [`spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L66705):**

  ```lm2
  image\libspng\spng_get_exif(input_ctx input_exif)
  ```

  **C implementation:** [spng.c:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5595)

  Source: [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:66698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66698) · [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:66698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66698)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_933bb68d5148cb4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:504 (libspng: spng_get_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:66698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66698)

- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L66723)

  **Call shape [`spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L66723):**

  ```lm2
  image\libspng\spng_get_hist(input_ctx input_hist)
  ```

  **C implementation:** [spng.c:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5517)

  Source: [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:66716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66716) · [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:66716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66716)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cd6e764b40429fae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:496 (libspng: spng_get_hist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:66716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66716)

- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L66920)

  **Call shape [`spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L66920):**

  ```lm2
  image\libspng\spng_get_time(input_ctx input_time)
  ```

  **C implementation:** [spng.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5556)

  Source: [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913) · [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_43883c54941048ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:499 (libspng: spng_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913)

- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L66711)

  **Call shape [`spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L66711):**

  ```lm2
  image\libspng\spng_set_exif(input_ctx input_exif)
  ```

  **C implementation:** [spng.c:6025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6025)

  Source: [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:66698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66698) · [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:66698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66698)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ef6e8b6578d40e63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:527 (libspng: spng_set_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:66698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66698)

- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L66729)

  **Call shape [`spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L66729):**

  ```lm2
  image\libspng\spng_set_hist(input_ctx input_hist)
  ```

  **C implementation:** [spng.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5900)

  Source: [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:66716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66716) · [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:66716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66716)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_432676ad50ad00a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:519 (libspng: spng_set_hist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:66716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66716)

- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L66926)

  **Call shape [`spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L66926):**

  ```lm2
  image\libspng\spng_set_time(input_ctx input_time)
  ```

  **C implementation:** [spng.c:5958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5958)

  Source: [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913) · [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_0561429a0da53c52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:522 (libspng: spng_set_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:66913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66913)

[All operator groups](../operators.en.md) · [Images](image.en.md)
