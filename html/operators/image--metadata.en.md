# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_libspng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64684) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68687) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_olive.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70110) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |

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

- [`image.lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L68806)

  0: it's one of the critical chunk types, 1: it's an ancillary chunk (see PNG standard)

  **Call shape [`lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L68806):**

  ```lm2
  image.lodepng\lodepng_chunk_ancillary(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2755)

  Source: [lodepng.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1057) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68800) · [lodepng.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1058) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68800)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_20d0bd0545563b5b).

  <a id="reading-method-capi_20d0bd0545563b5b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L69150)

  Appends chunk to the data in out. The given chunk should already have its chunk header. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

  **Call shape [`lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L69150):**

  ```lm2
  image.lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2842)

  Source: [lodepng.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1094) · [LMX adapter: image.lm2:69139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69139) · [lodepng.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1099) · [LMX adapter: image.lm2:69139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69139)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_95c30cd6def3ade7).

  <a id="reading-method-capi_95c30cd6def3ade7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L68828)

  returns 0 if the crc is correct, 1 if it's incorrect (0 for OK as usual!)

  **Call shape [`lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L68828):**

  ```lm2
  image.lodepng\lodepng_chunk_check_crc(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2781)

  Source: [lodepng.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1070) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68822) · [lodepng.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1071) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68822)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_857fc7f65c859625).

  <a id="reading-method-capi_857fc7f65c859625"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L69308)

  Appends new chunk to out. The chunk to append is given by giving its length, type and data separately. The type is a 4-letter string. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

  **Call shape [`lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L69308):**

  ```lm2
  image.lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2905)

  Source: [lodepng.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1101) · [LMX adapter: image.lm2:69292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69292) · [lodepng.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1107) · [LMX adapter: image.lm2:69292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4e58c8b740030ae3).

  <a id="reading-method-capi_4e58c8b740030ae3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L69700)

  get pointer to the data of the chunk, where the input points to the header of the chunk

  **Call shape [`lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L69700):**

  ```lm2
  image.lodepng\lodepng_chunk_data(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2773)

  Source: [lodepng.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1066) · [LMX adapter: image.lm2:69694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69694) · [lodepng.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1067) · [LMX adapter: image.lm2:69694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69694)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_19309b1e0b661c57).

  <a id="reading-method-capi_19309b1e0b661c57"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L68786)

  **Call shape [`lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L68786):**

  ```lm2
  image.lodepng\lodepng_chunk_data_const(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2777)

  Source: [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:68781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68781) · [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:68781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68781)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_3a4f49f323c571e5).

  <a id="reading-method-capi_3a4f49f323c571e5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L69465)

  Finds the first chunk with the given type in the range [chunk, end), or returns NULL if not found.

  **Call shape [`lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L69465):**

  ```lm2
  image.lodepng\lodepng_chunk_find(input_chunk input_end input_type)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2826)

  Source: [lodepng.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1090) · [LMX adapter: image.lm2:69456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69456) · [lodepng.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1091) · [LMX adapter: image.lm2:69456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69456)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_856195355132512f).

  <a id="reading-method-capi_856195355132512f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L68932)

  **Call shape [`lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L68932):**

  ```lm2
  image.lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2834)

  Source: [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:68924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68924) · [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:68924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_837546cb5e998ca2).

  <a id="reading-method-capi_837546cb5e998ca2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L69723)

  generates the correct CRC from the data and puts it in the last 4 bytes of the chunk

  **Call shape [`lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L69723):**

  ```lm2
  image.lodepng\lodepng_chunk_generate_crc(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2790)

  Source: [lodepng.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1073) · [LMX adapter: image.lm2:69718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69718) · [lodepng.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1074) · [LMX adapter: image.lm2:69718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_b62d3d83e03e107f).

  <a id="reading-method-capi_b62d3d83e03e107f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L68835)

  Gets the length of the data of the chunk. Total chunk length has 12 bytes more. There must be at least 4 bytes to read from. If the result value is too large, it may be corrupt data.

  **Call shape [`lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L68835):**

  ```lm2
  image.lodepng\lodepng_chunk_length(input_chunk)
  ```

  <a id="worked-capi_e2c04f972e478c6c"></a>
  **LMX example · `lodepng_chunk_length`**

  Compare the result of `lodepng_chunk_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint image.lodepng\lodepng_chunk_length(chunk)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation in original .cpp:** [lodepng.cpp:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2728)

  Source: [lodepng.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1044) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68822) · [lodepng.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1049) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68822)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e2c04f972e478c6c).

  <a id="reading-method-capi_e2c04f972e478c6c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L69714)

  Iterate to next chunks, allows iterating through all chunks of the PNG file.

  **Call shape [`lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L69714):**

  ```lm2
  image.lodepng\lodepng_chunk_next(input_chunk input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Iterate to next chunks, allows iterating through all chunks of the PNG file. Input must be at the beginning of a chunk (result of a previous lodepng_chunk_next call, or the 8th byte of a PNG file which always has the first chunk), or alternatively may point to the first byte of the PNG file (which is not a chunk but the magic header, the function will then skip over it and return the first real chunk). Will output pointer to the start of the next chunk, or at or beyond end of the file if there is no more chunk after this or possibly if the chunk is corrupt. Start this process at the 8th byte of the PNG file. In a non-corrupt PNG file, the last chunk should have name "IEND".

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2796)

  Source: [lodepng.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1076) · [LMX adapter: image.lm2:69704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69704) · [lodepng.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1087) · [LMX adapter: image.lm2:69704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69704)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_96866e22aa5c2733).

  <a id="reading-method-capi_96866e22aa5c2733"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L68796)

  **Call shape [`lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L68796):**

  ```lm2
  image.lodepng\lodepng_chunk_next_const(input_chunk input_end)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2811)

  Source: [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:68790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68790) · [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:68790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68790)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e0aa9647e31e651e).

  <a id="reading-method-capi_e0aa9647e31e651e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L68812)

  0: public, 1: private (see PNG standard)

  **Call shape [`lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L68812):**

  ```lm2
  image.lodepng\lodepng_chunk_private(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2759)

  Source: [lodepng.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1060) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68800) · [lodepng.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1061) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68800)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_76cbdbdd9beda4de).

  <a id="reading-method-capi_76cbdbdd9beda4de"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L68818)

  0: the chunk is unsafe to copy, 1: the chunk is safe to copy (see PNG standard)

  **Call shape [`lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L68818):**

  ```lm2
  image.lodepng\lodepng_chunk_safetocopy(input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2769)

  Source: [lodepng.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1063) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68800) · [lodepng.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1064) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68800)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_2ea9e4e2560964af).

  <a id="reading-method-capi_2ea9e4e2560964af"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L68860)

  puts the 4-byte type in null terminated string

  **Call shape [`lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L68860):**

  ```lm2
  image.lodepng\lodepng_chunk_type(input_type input_chunk)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2732)

  Source: [lodepng.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1051) · [LMX adapter: image.lm2:68853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68853) · [lodepng.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1052) · [LMX adapter: image.lm2:68853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68853)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c2c4ffb24c61c247).

  <a id="reading-method-capi_c2c4ffb24c61c247"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L68919)

  check if the type is the given type

  **Call shape [`lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L68919):**

  ```lm2
  image.lodepng\lodepng_chunk_type_equals(input_chunk input_type)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2738)

  Source: [lodepng.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1054) · [LMX adapter: image.lm2:68911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68911) · [lodepng.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1055) · [LMX adapter: image.lm2:68911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68911)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ebfc725fa75d230c).

  <a id="reading-method-capi_ebfc725fa75d230c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L69117)

  Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos).

  **Call shape [`lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L69117):**

  ```lm2
  image.lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos).

  Supports most metadata chunks from the PNG standard (gAMA, bKGD, tEXt, ...). Ignores unsupported, unknown, non-metadata or IHDR chunks (without error). Requirements: &in[pos] must point to start of a chunk, must use regular lodepng_inspect first since format of most other chunks depends on IHDR, and if there is a PLTE chunk, that one must be inspected before tRNS or bKGD.

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:5252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5252)

  Source: [lodepng.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-998) · [LMX adapter: image.lm2:69103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69103) · [lodepng.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1010) · [LMX adapter: image.lm2:69103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69103)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_948828f91e37bfec).

  <a id="reading-method-capi_948828f91e37bfec"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L64919)

  **Call shape [`spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L64919):**

  ```lm2
  image.libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **C implementation:** [spng.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5171)

  Source: [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:64911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64911) · [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:64911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64911)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_320bdd9d66326134).

  <a id="reading-method-capi_320bdd9d66326134"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65254)

  **Call shape [`spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65254):**

  ```lm2
  image.libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **C implementation:** [spng.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5565)

  Source: [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:65245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65245) · [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:65245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65245)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d605b95fb618cd95).

  <a id="reading-method-capi_d605b95fb618cd95"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L65319)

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

  **Call shape [`spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L65319):**

  ```lm2
  image.libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **C implementation:** [spng.c:5160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5160)

  Source: [spng.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-455) · [LMX adapter: image.lm2:65311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65311) · [example.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c5cdda4b1ce8edfa).

  <a id="reading-method-capi_c5cdda4b1ce8edfa"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65268)

  **Call shape [`spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65268):**

  ```lm2
  image.libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **C implementation:** [spng.c:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5972)

  Source: [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:65259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65259) · [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:65259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65259)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b1772870dbe4b966).

  <a id="reading-method-capi_b1772870dbe4b966"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-metadata-text"></a>
### Text entries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info`, `color` | PNG context or metadata description being read or modified. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Text keys/entries, language and translated key; text-drawing operations instead take a string, font, canvas and position. |

- [`image.lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L69040)

  push back the 4 texts of 1 chunk at once

  **Call shape [`lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L69040):**

  ```lm2
  image.lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3293)

  Source: [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:69029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69029) · [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:69029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69029)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_26d5e7736706b048).

  <a id="reading-method-capi_26d5e7736706b048"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L69024)

  push back both texts at once

  **Call shape [`lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L69024):**

  ```lm2
  image.lodepng\lodepng_add_text(input_info input_key input_str)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3215)

  Source: [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:69015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69015) · [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:69015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69015)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_8bb31ea405765036).

  <a id="reading-method-capi_8bb31ea405765036"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L69603)

  use this to clear the itexts again after you filled them in

  **Call shape [`lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L69603):**

  ```lm2
  image.lodepng\lodepng_clear_itext(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3263)

  Source: [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586) · [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_750251b9d3ca687d).

  <a id="reading-method-capi_750251b9d3ca687d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L69609)

  use this to clear the texts again after you filled them in

  **Call shape [`lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L69609):**

  ```lm2
  image.lodepng\lodepng_clear_text(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3219)

  Source: [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586) · [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a4bb3a5e32ae5d04).

  <a id="reading-method-capi_a4bb3a5e32ae5d04"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L69734)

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

  **Call shape [`lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L69734):**

  ```lm2
  image.lodepng\lodepng_error_text(input_code)
  ```

  <a id="worked-capi_239ae9440e2ecd14"></a>
  **LMX example · `lodepng_error_text`**

  Save the address returned by `lodepng_error_text` and check it before accessing the data.

  ```lm2
  const: address :@char image.lodepng\lodepng_error_text(code)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation in original .cpp:** [lodepng.cpp:6926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6926)

  Source: [lodepng.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-307) · [LMX adapter: image.lm2:69728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69728) · [lodepng.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-308) · [LMX adapter: image.lm2:69728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69728)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_239ae9440e2ecd14).

  <a id="reading-method-capi_239ae9440e2ecd14"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.olivec_text`](../../docs/core_catalog/bindings/image.lm2#L70159)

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

  **Call shape [`olivec_text`](../../docs/core_catalog/bindings/image.lm2#L70159):**

  ```lm2
  image.olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
  ```

  **C implementation:** [olive.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-891)

  Source: [olive.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-433) · [dots3d.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=en#line-65)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_91dd8ebf683f2dd3).

  <a id="reading-method-capi_91dd8ebf683f2dd3"></a>

  [Explore: How vector shapes turn into pixels on a screen](../read.html?doc=html/reading/raster-vector.en.md&lang=en)

- [`image.spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L65190)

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

  **Call shape [`spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L65190):**

  ```lm2
  image.libspng\spng_get_text(input_ctx input_text input_n_text)
  ```

  **C implementation:** [spng.c:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5476)

  Source: [spng.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-494) · [LMX adapter: image.lm2:65181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65181) · [example.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_85d86ee91fa46533).

  <a id="reading-method-capi_85d86ee91fa46533"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L65204)

  **Call shape [`spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L65204):**

  ```lm2
  image.libspng\spng_set_text(input_ctx input_text input_n_text)
  ```

  **C implementation:** [spng.c:5790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5790)

  Source: [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:65195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65195) · [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:65195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65195)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4bce1856987fa2fe).

  <a id="reading-method-capi_4bce1856987fa2fe"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-metadata-color"></a>
### Color profiles and transparency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx` | PNG context or metadata description being read or modified. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image.spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64945)

  **Call shape [`spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64945):**

  ```lm2
  image.libspng\spng_get_bkgd(input_ctx input_bkgd)
  ```

  <a id="worked-capi_6fb9848c8f91d4d8"></a>
  **LMX example · `spng_get_bkgd`**

  Compare the result of `spng_get_bkgd` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image.libspng\spng_get_bkgd(ctx bkgd), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [spng.c:5508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5508)

  Source: [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64938) · [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64938)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_6fb9848c8f91d4d8).

  <a id="reading-method-capi_6fb9848c8f91d4d8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L64963)

  **Call shape [`spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L64963):**

  ```lm2
  image.libspng\spng_get_chrm(input_ctx input_chrm)
  ```

  **C implementation:** [spng.c:5403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5403)

  Source: [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64956) · [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64956)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_deaede90f813cb30).

  <a id="reading-method-capi_deaede90f813cb30"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64982)

  **Call shape [`spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64982):**

  ```lm2
  image.libspng\spng_get_chrm_int(input_ctx input_chrm_int)
  ```

  **C implementation:** [spng.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5419)

  Source: [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64974) · [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64974)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d63205329bc59ec6).

  <a id="reading-method-capi_d63205329bc59ec6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L64892)

  **Call shape [`spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L64892):**

  ```lm2
  image.libspng\spng_get_gama(input_ctx input_gamma)
  ```

  **C implementation:** [spng.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5428)

  Source: [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:64885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64885) · [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:64885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64885)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_eee11fabec716af0).

  <a id="reading-method-capi_eee11fabec716af0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65281)

  **Call shape [`spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65281):**

  ```lm2
  image.libspng\spng_get_gama_int(input_ctx input_gama_int)
  ```

  **C implementation:** [spng.c:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5438)

  Source: [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:65273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65273) · [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:65273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65273)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b5d0a2e23610f60c).

  <a id="reading-method-capi_b5d0a2e23610f60c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L65037)

  **Call shape [`spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L65037):**

  ```lm2
  image.libspng\spng_get_iccp(input_ctx input_iccp)
  ```

  **C implementation:** [spng.c:5448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5448)

  Source: [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65030) · [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65030)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9cc24b9f62e4ac59).

  <a id="reading-method-capi_9cc24b9f62e4ac59"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L65093)

  **Call shape [`spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L65093):**

  ```lm2
  image.libspng\spng_get_phys(input_ctx input_phys)
  ```

  **C implementation:** [spng.c:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5526)

  Source: [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65086) · [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65086)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_517f16e65effa478).

  <a id="reading-method-capi_517f16e65effa478"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L65142)

  **Call shape [`spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L65142):**

  ```lm2
  image.libspng\spng_get_sbit(input_ctx input_sbit)
  ```

  **C implementation:** [spng.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5457)

  Source: [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65135) · [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65135)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_f47f9d8011342bcc).

  <a id="reading-method-capi_f47f9d8011342bcc"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L65162)

  **Call shape [`spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L65162):**

  ```lm2
  image.libspng\spng_get_splt(input_ctx input_splt input_n_splt)
  ```

  **C implementation:** [spng.c:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5535)

  Source: [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:65153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65153) · [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:65153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65153)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_b2bc33c178583cec).

  <a id="reading-method-capi_b2bc33c178583cec"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L65306)

  **Call shape [`spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L65306):**

  ```lm2
  image.libspng\spng_get_srgb(input_ctx input_rendering_intent)
  ```

  **C implementation:** [spng.c:5466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5466)

  Source: [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:65299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65299) · [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:65299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65299)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_5d4f8083ddb456a8).

  <a id="reading-method-capi_5d4f8083ddb456a8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L65234)

  **Call shape [`spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L65234):**

  ```lm2
  image.libspng\spng_get_trns(input_ctx input_trns)
  ```

  **C implementation:** [spng.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5394)

  Source: [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65227) · [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65227)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_63204cdff044708e).

  <a id="reading-method-capi_63204cdff044708e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64951)

  **Call shape [`spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64951):**

  ```lm2
  image.libspng\spng_set_bkgd(input_ctx input_bkgd)
  ```

  **C implementation:** [spng.c:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5870)

  Source: [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64938) · [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64938)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_20847bca5987fab3).

  <a id="reading-method-capi_20847bca5987fab3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L64969)

  **Call shape [`spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L64969):**

  ```lm2
  image.libspng\spng_set_chrm(input_ctx input_chrm)
  ```

  **C implementation:** [spng.c:5671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5671)

  Source: [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64956) · [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64956)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d165cf79c69697a7).

  <a id="reading-method-capi_d165cf79c69697a7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64989)

  **Call shape [`spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64989):**

  ```lm2
  image.libspng\spng_set_chrm_int(input_ctx input_chrm_int)
  ```

  **C implementation:** [spng.c:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5696)

  Source: [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64974) · [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64974)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ea4af888dd2f8b7f).

  <a id="reading-method-capi_ea4af888dd2f8b7f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L64773)

  **Call shape [`spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L64773):**

  ```lm2
  image.libspng\spng_set_gama(input_ctx input_gamma)
  ```

  **C implementation:** [spng.c:5710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5710)

  Source: [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:64766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64766) · [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:64766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64766)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_872c65ae304a9c91).

  <a id="reading-method-capi_872c65ae304a9c91"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65331)

  **Call shape [`spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65331):**

  ```lm2
  image.libspng\spng_set_gama_int(input_ctx input_gamma)
  ```

  **C implementation:** [spng.c:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5727)

  Source: [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:65324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65324) · [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:65324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65324)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_76554bfab8ea74de).

  <a id="reading-method-capi_76554bfab8ea74de"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L65043)

  **Call shape [`spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L65043):**

  ```lm2
  image.libspng\spng_set_iccp(input_ctx input_iccp)
  ```

  **C implementation:** [spng.c:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5742)

  Source: [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65030) · [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65030)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4ad1202d5dfc8748).

  <a id="reading-method-capi_4ad1202d5dfc8748"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L65099)

  **Call shape [`spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L65099):**

  ```lm2
  image.libspng\spng_set_phys(input_ctx input_phys)
  ```

  **C implementation:** [spng.c:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5914)

  Source: [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65086) · [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65086)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_bb795d9db1b20869).

  <a id="reading-method-capi_bb795d9db1b20869"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L65148)

  **Call shape [`spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L65148):**

  ```lm2
  image.libspng\spng_set_sbit(input_ctx input_sbit)
  ```

  **C implementation:** [spng.c:5760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5760)

  Source: [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65135) · [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65135)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_8f430d3fee5d574c).

  <a id="reading-method-capi_8f430d3fee5d574c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L65176)

  **Call shape [`spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L65176):**

  ```lm2
  image.libspng\spng_set_splt(input_ctx input_splt input_n_splt)
  ```

  **C implementation:** [spng.c:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5928)

  Source: [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:65167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65167) · [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:65167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65167)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4e4b724b67114884).

  <a id="reading-method-capi_4e4b724b67114884"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L65356)

  **Call shape [`spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L65356):**

  ```lm2
  image.libspng\spng_set_srgb(input_ctx input_rendering_intent)
  ```

  **C implementation:** [spng.c:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5776)

  Source: [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:65349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65349) · [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:65349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65349)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_584d1d5b95625ef9).

  <a id="reading-method-capi_584d1d5b95625ef9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L65240)

  **Call shape [`spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L65240):**

  ```lm2
  image.libspng\spng_set_trns(input_ctx input_trns)
  ```

  **C implementation:** [spng.c:5639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5639)

  Source: [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65227) · [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65227)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_68a86cf2ff716256).

  <a id="reading-method-capi_68a86cf2ff716256"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-metadata-fields"></a>
### Other image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info` | PNG context or metadata description being read or modified. |
| `hist`, `exif`, `exif_size`, `time` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image.lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L69591)

  use this to clear the exif metadata again after you filled it in

  **Call shape [`lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L69591):**

  ```lm2
  image.lodepng\lodepng_clear_exif(input_info)
  ```

  <a id="worked-capi_8e2df04a927711c7"></a>
  **LMX example · `lodepng_clear_exif`**

  Call `lodepng_clear_exif` only after a settings change.

  ```lm2
  if: settingsChanged
      image.lodepng\lodepng_clear_exif(info)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation in original .cpp:** [lodepng.cpp:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3351)

  Source: [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586) · [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_8e2df04a927711c7).

  <a id="reading-method-capi_8e2df04a927711c7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L69072)

  replaces if exists

  **Call shape [`lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L69072):**

  ```lm2
  image.lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3332)

  Source: [lodepng.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-791) · [LMX adapter: image.lm2:69062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69062) · [lodepng.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-792) · [LMX adapter: image.lm2:69062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69062)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a0534406bb2d535b).

  <a id="reading-method-capi_a0534406bb2d535b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L65001)

  **Call shape [`spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L65001):**

  ```lm2
  image.libspng\spng_get_exif(input_ctx input_exif)
  ```

  **C implementation:** [spng.c:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5595)

  Source: [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64994) · [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64994)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_933bb68d5148cb4a).

  <a id="reading-method-capi_933bb68d5148cb4a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L65019)

  **Call shape [`spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L65019):**

  ```lm2
  image.libspng\spng_get_hist(input_ctx input_hist)
  ```

  **C implementation:** [spng.c:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5517)

  Source: [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65012) · [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65012)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cd6e764b40429fae).

  <a id="reading-method-capi_cd6e764b40429fae"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L65216)

  **Call shape [`spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L65216):**

  ```lm2
  image.libspng\spng_get_time(input_ctx input_time)
  ```

  **C implementation:** [spng.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5556)

  Source: [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65209) · [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65209)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_43883c54941048ea).

  <a id="reading-method-capi_43883c54941048ea"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L65007)

  **Call shape [`spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L65007):**

  ```lm2
  image.libspng\spng_set_exif(input_ctx input_exif)
  ```

  **C implementation:** [spng.c:6025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6025)

  Source: [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64994) · [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64994)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ef6e8b6578d40e63).

  <a id="reading-method-capi_ef6e8b6578d40e63"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L65025)

  **Call shape [`spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L65025):**

  ```lm2
  image.libspng\spng_set_hist(input_ctx input_hist)
  ```

  **C implementation:** [spng.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5900)

  Source: [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65012) · [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65012)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_432676ad50ad00a4).

  <a id="reading-method-capi_432676ad50ad00a4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L65222)

  **Call shape [`spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L65222):**

  ```lm2
  image.libspng\spng_set_time(input_ctx input_time)
  ```

  **C implementation:** [spng.c:5958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5958)

  Source: [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65209) · [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65209)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_0561429a0da53c52).

  <a id="reading-method-capi_0561429a0da53c52"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

[All operator groups](../operators.en.md) · [Images](image.en.md)
