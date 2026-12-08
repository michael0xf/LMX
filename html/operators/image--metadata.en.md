# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67588) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71783) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73281) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |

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

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L71952)

  0: it's one of the critical chunk types, 1: it's an ancillary chunk (see PNG standard)

  **Call shape [`lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L71952):**

  ```lm2
  image\lodepng\lodepng_chunk_ancillary(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2755)

  Source: [lodepng.h:1057](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1057) · [lodepng.h:1058](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_20d0bd0545563b5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_ancillary](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058)

- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L72307)

  Appends chunk to the data in out. The given chunk should already have its chunk header. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

  **Call shape [`lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L72307):**

  ```lm2
  image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2842)

  Source: [lodepng.h:1094](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1094) · [lodepng.h:1099](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_95c30cd6def3ade7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_append](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099)

- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L71974)

  returns 0 if the crc is correct, 1 if it's incorrect (0 for OK as usual!)

  **Call shape [`lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L71974):**

  ```lm2
  image\lodepng\lodepng_chunk_check_crc(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2781)

  Source: [lodepng.h:1070](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1070) · [lodepng.h:1071](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_857fc7f65c859625).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_check_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071)

- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L72466)

  Appends new chunk to out. The chunk to append is given by giving its length, type and data separately. The type is a 4-letter string. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

  **Call shape [`lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L72466):**

  ```lm2
  image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2905)

  Source: [lodepng.h:1101](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1101) · [lodepng.h:1107](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4e58c8b740030ae3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_create](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107)

- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L72868)

  get pointer to the data of the chunk, where the input points to the header of the chunk

  **Call shape [`lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L72868):**

  ```lm2
  image\lodepng\lodepng_chunk_data(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2773)

  Source: [lodepng.h:1066](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1066) · [lodepng.h:1067](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_19309b1e0b661c57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_data](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067)

- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L71931)

  **Call shape [`lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L71931):**

  ```lm2
  image\lodepng\lodepng_chunk_data_const(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2777)

  Source: [lodepng.h:1068](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068) · [lodepng.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_3a4f49f323c571e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_data_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068)

- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L72631)

  Finds the first chunk with the given type in the range [chunk, end), or returns NULL if not found.

  **Call shape [`lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L72631):**

  ```lm2
  image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2826)

  Source: [lodepng.h:1090](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1090) · [lodepng.h:1091](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_856195355132512f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_find](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091)

- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L72081)

  **Call shape [`lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L72081):**

  ```lm2
  image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2834)

  Source: [lodepng.h:1092](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092) · [lodepng.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1092)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_837546cb5e998ca2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_find_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092)

- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L72892)

  generates the correct CRC from the data and puts it in the last 4 bytes of the chunk

  **Call shape [`lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L72892):**

  ```lm2
  image\lodepng\lodepng_chunk_generate_crc(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2790)

  Source: [lodepng.h:1073](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1073) · [lodepng.h:1074](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b62d3d83e03e107f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_generate_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074)

- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L71981)

  Gets the length of the data of the chunk. Total chunk length has 12 bytes more. There must be at least 4 bytes to read from. If the result value is too large, it may be corrupt data.

  **Call shape [`lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L71981):**

  ```lm2
  image\lodepng\lodepng_chunk_length(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2728)

  Source: [lodepng.h:1044](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1044) · [lodepng.h:1049](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e2c04f972e478c6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_length](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049)

- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L72883)

  Iterate to next chunks, allows iterating through all chunks of the PNG file. Input must be at the beginning of a chunk (result of a previous lodepng_chunk_next call, or the 8th byte of a PNG file which always has the first chunk), or alternatively may point to the first byte of the PNG file (which is not a chunk but the magic header, the function will then skip over it and return the first real chunk). Will output pointer to the start of the next chunk, or at or beyond end of the file if there is no more chunk after this or possibly if the chunk is corrupt. Start this process at the 8th byte of the PNG file. In a non-corrupt PNG file, the last chunk should have name "IEND".

  **Call shape [`lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L72883):**

  ```lm2
  image\lodepng\lodepng_chunk_next(input_chunk input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2796)

  Source: [lodepng.h:1076](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1076) · [lodepng.h:1087](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_96866e22aa5c2733).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_next](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087)

- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L71942)

  **Call shape [`lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L71942):**

  ```lm2
  image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2811)

  Source: [lodepng.h:1088](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088) · [lodepng.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e0aa9647e31e651e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_next_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088)

- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L71958)

  0: public, 1: private (see PNG standard)

  **Call shape [`lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L71958):**

  ```lm2
  image\lodepng\lodepng_chunk_private(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2759)

  Source: [lodepng.h:1060](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1060) · [lodepng.h:1061](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_76cbdbdd9beda4de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_private](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061)

- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L71964)

  0: the chunk is unsafe to copy, 1: the chunk is safe to copy (see PNG standard)

  **Call shape [`lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L71964):**

  ```lm2
  image\lodepng\lodepng_chunk_safetocopy(input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2769)

  Source: [lodepng.h:1063](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1063) · [lodepng.h:1064](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2ea9e4e2560964af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_safetocopy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064)

- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L72006)

  puts the 4-byte type in null terminated string

  **Call shape [`lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L72006):**

  ```lm2
  image\lodepng\lodepng_chunk_type(input_type input_chunk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2732)

  Source: [lodepng.h:1051](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1051) · [lodepng.h:1052](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c2c4ffb24c61c247).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052)

- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L72067)

  check if the type is the given type

  **Call shape [`lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L72067):**

  ```lm2
  image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2738)

  Source: [lodepng.h:1054](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1054) · [lodepng.h:1055](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ebfc725fa75d230c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_type_equals](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055)

- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L72274)

  Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos). Supports most metadata chunks from the PNG standard (gAMA, bKGD, tEXt, ...). Ignores unsupported, unknown, non-metadata or IHDR chunks (without error). Requirements: &in[pos] must point to start of a chunk, must use regular lodepng_inspect first since format of most other chunks depends on IHDR, and if there is a PLTE chunk, that one must be inspected before tRNS or bKGD.

  **Call shape [`lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L72274):**

  ```lm2
  image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:5252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5252)

  Source: [lodepng.h:998](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L998) · [lodepng.h:1010](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_948828f91e37bfec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_inspect_chunk](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010)

- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67836)

  **Call shape [`spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67836):**

  ```lm2
  image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5171)

  Source: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456) · [spng.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_320bdd9d66326134).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)

- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68169)

  **Call shape [`spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68169):**

  ```lm2
  image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5565)

  Source: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500) · [spng.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d605b95fb618cd95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)

- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L68235)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L68235):**

  ```lm2
  image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5160)

  Source: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c5cdda4b1ce8edfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455)

- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68183)

  **Call shape [`spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68183):**

  ```lm2
  image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5972)

  Source: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523) · [spng.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b1772870dbe4b966).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)

<a id="family-metadata-text"></a>
### Text entries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info`, `color` | PNG context or metadata description being read or modified. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Text keys/entries, language and translated key; text-drawing operations instead take a string, font, canvas and position. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L72197)

  push back the 4 texts of 1 chunk at once

  **Call shape [`lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L72197):**

  ```lm2
  image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3293)

  Source: [lodepng.h:783](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783) · [lodepng.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_26d5e7736706b048).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_add_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783)

- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L72178)

  push back both texts at once

  **Call shape [`lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L72178):**

  ```lm2
  image\lodepng\lodepng_add_text(input_info input_key input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3215)

  Source: [lodepng.h:780](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780) · [lodepng.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L780)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_8bb31ea405765036).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_add_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780)

- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L72771)

  use this to clear the itexts again after you filled them in

  **Call shape [`lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L72771):**

  ```lm2
  image\lodepng\lodepng_clear_itext(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3263)

  Source: [lodepng.h:785](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785) · [lodepng.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L785)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_750251b9d3ca687d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785)

- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L72777)

  use this to clear the texts again after you filled them in

  **Call shape [`lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L72777):**

  ```lm2
  image\lodepng\lodepng_clear_text(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3219)

  Source: [lodepng.h:781](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781) · [lodepng.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a4bb3a5e32ae5d04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781)

- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L72903)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L72903):**

  ```lm2
  image\lodepng\lodepng_error_text(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:6926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6926)

  Source: [lodepng.h:307](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L307) · [lodepng.h:308](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_239ae9440e2ecd14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_error_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308)

- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L73330)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  **Call shape [`olivec_text`](../../docs/core_catalog/bindings/image.lm2#L73330):**

  ```lm2
  image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-891)

  Source: [olive.c:433](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433) · [dots3d.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_91dd8ebf683f2dd3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_text](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433)

- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L68105)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L68105):**

  ```lm2
  image\libspng\spng_get_text(input_ctx input_text input_n_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5476)

  Source: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_85d86ee91fa46533).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494)

- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L68119)

  **Call shape [`spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L68119):**

  ```lm2
  image\libspng\spng_set_text(input_ctx input_text input_n_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5790)

  Source: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517) · [spng.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4bce1856987fa2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)

<a id="family-metadata-color"></a>
### Color profiles and transparency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx` | PNG context or metadata description being read or modified. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67862)

  **Call shape [`spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67862):**

  ```lm2
  image\libspng\spng_get_bkgd(input_ctx input_bkgd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5508)

  Source: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495) · [spng.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_6fb9848c8f91d4d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)

- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L67880)

  **Call shape [`spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L67880):**

  ```lm2
  image\libspng\spng_get_chrm(input_ctx input_chrm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5403)

  Source: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487) · [spng.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_deaede90f813cb30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)

- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67898)

  **Call shape [`spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67898):**

  ```lm2
  image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5419)

  Source: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488) · [spng.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d63205329bc59ec6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)

- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L67808)

  **Call shape [`spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L67808):**

  ```lm2
  image\libspng\spng_get_gama(input_ctx input_gamma)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5428)

  Source: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489) · [spng.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_eee11fabec716af0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)

- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68195)

  **Call shape [`spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68195):**

  ```lm2
  image\libspng\spng_get_gama_int(input_ctx input_gama_int)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5438)

  Source: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490) · [spng.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b5d0a2e23610f60c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)

- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L67952)

  **Call shape [`spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L67952):**

  ```lm2
  image\libspng\spng_get_iccp(input_ctx input_iccp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5448)

  Source: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491) · [spng.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9cc24b9f62e4ac59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)

- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L68008)

  **Call shape [`spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L68008):**

  ```lm2
  image\libspng\spng_get_phys(input_ctx input_phys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5526)

  Source: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497) · [spng.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_517f16e65effa478).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)

- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L68057)

  **Call shape [`spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L68057):**

  ```lm2
  image\libspng\spng_get_sbit(input_ctx input_sbit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5457)

  Source: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492) · [spng.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_f47f9d8011342bcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)

- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L68077)

  **Call shape [`spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L68077):**

  ```lm2
  image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5535)

  Source: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498) · [spng.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b2bc33c178583cec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)

- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L68221)

  **Call shape [`spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L68221):**

  ```lm2
  image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5466)

  Source: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493) · [spng.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_5d4f8083ddb456a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)

- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L68149)

  **Call shape [`spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L68149):**

  ```lm2
  image\libspng\spng_get_trns(input_ctx input_trns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5394)

  Source: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486) · [spng.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L486)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_63204cdff044708e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)

- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67868)

  **Call shape [`spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67868):**

  ```lm2
  image\libspng\spng_set_bkgd(input_ctx input_bkgd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5870)

  Source: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518) · [spng.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_20847bca5987fab3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)

- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L67886)

  **Call shape [`spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L67886):**

  ```lm2
  image\libspng\spng_set_chrm(input_ctx input_chrm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5671)

  Source: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510) · [spng.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d165cf79c69697a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)

- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67904)

  **Call shape [`spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67904):**

  ```lm2
  image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5696)

  Source: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511) · [spng.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ea4af888dd2f8b7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)

- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L67687)

  **Call shape [`spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L67687):**

  ```lm2
  image\libspng\spng_set_gama(input_ctx input_gamma)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5710)

  Source: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512) · [spng.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_872c65ae304a9c91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)

- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68247)

  **Call shape [`spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68247):**

  ```lm2
  image\libspng\spng_set_gama_int(input_ctx input_gamma)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5727)

  Source: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513) · [spng.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_76554bfab8ea74de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)

- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L67958)

  **Call shape [`spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L67958):**

  ```lm2
  image\libspng\spng_set_iccp(input_ctx input_iccp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5742)

  Source: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514) · [spng.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4ad1202d5dfc8748).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)

- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L68014)

  **Call shape [`spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L68014):**

  ```lm2
  image\libspng\spng_set_phys(input_ctx input_phys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5914)

  Source: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520) · [spng.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_bb795d9db1b20869).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)

- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L68063)

  **Call shape [`spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L68063):**

  ```lm2
  image\libspng\spng_set_sbit(input_ctx input_sbit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5760)

  Source: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515) · [spng.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_8f430d3fee5d574c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)

- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L68091)

  **Call shape [`spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L68091):**

  ```lm2
  image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5928)

  Source: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521) · [spng.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4e4b724b67114884).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)

- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L68273)

  **Call shape [`spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L68273):**

  ```lm2
  image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5776)

  Source: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516) · [spng.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_584d1d5b95625ef9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)

- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L68155)

  **Call shape [`spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L68155):**

  ```lm2
  image\libspng\spng_set_trns(input_ctx input_trns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5639)

  Source: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509) · [spng.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_68a86cf2ff716256).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)

<a id="family-metadata-fields"></a>
### Other image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info` | PNG context or metadata description being read or modified. |
| `hist`, `exif`, `exif_size`, `time` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L72759)

  use this to clear the exif metadata again after you filled it in

  **Call shape [`lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L72759):**

  ```lm2
  image\lodepng\lodepng_clear_exif(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3351)

  Source: [lodepng.h:793](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793) · [lodepng.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L793)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_8e2df04a927711c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793)

- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L72229)

  replaces if exists

  **Call shape [`lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L72229):**

  ```lm2
  image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3332)

  Source: [lodepng.h:791](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L791) · [lodepng.h:792](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a0534406bb2d535b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_set_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792)

- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L67916)

  **Call shape [`spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L67916):**

  ```lm2
  image\libspng\spng_get_exif(input_ctx input_exif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5595)

  Source: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504) · [spng.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_933bb68d5148cb4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)

- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L67934)

  **Call shape [`spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L67934):**

  ```lm2
  image\libspng\spng_get_hist(input_ctx input_hist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5517)

  Source: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496) · [spng.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cd6e764b40429fae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)

- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L68131)

  **Call shape [`spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L68131):**

  ```lm2
  image\libspng\spng_get_time(input_ctx input_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5556)

  Source: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499) · [spng.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_43883c54941048ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)

- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L67922)

  **Call shape [`spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L67922):**

  ```lm2
  image\libspng\spng_set_exif(input_ctx input_exif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:6025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6025)

  Source: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527) · [spng.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ef6e8b6578d40e63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)

- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L67940)

  **Call shape [`spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L67940):**

  ```lm2
  image\libspng\spng_set_hist(input_ctx input_hist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5900)

  Source: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519) · [spng.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_432676ad50ad00a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)

- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L68137)

  **Call shape [`spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L68137):**

  ```lm2
  image\libspng\spng_set_time(input_ctx input_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5958)

  Source: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522) · [spng.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_0561429a0da53c52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)

[All operator groups](../operators.en.md) · [Images](image.en.md)
