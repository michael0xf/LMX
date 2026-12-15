# Barcodes

Barcodes — the libdmtx library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\barcode`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libdmtx | [Help](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L31) | Encode and decode Data Matrix symbols and use the supporting two-dimensional geometry routines. |

## Contents

- [Code creation](#purpose-encoding)
- [Code recognition](#purpose-decoding)
- [Data and recognition results](#purpose-results)
- [Images, options and resources](#purpose-configuration)

<a id="purpose-encoding"></a>
## Code creation

Data Matrix encoding starts with an encoder context and input bytes. Options control symbol shape and size; the resulting image belongs to the encoder context.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `enc`, `dec`, `img`, `reg` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `pxl`, `width`, `height`, `pack`, `bitsPerChannel`, `channelStart`, `totalBytes` | Pixel storage, dimensions and channel layout; totalBytes bounds the available array. |
| `s`, `n` | Message input bytes and count for encoding. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `scale`, `sizeIdx`, `symbolFormat`, `bReaderProgramming`, `headerBytes`, `style` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L771)

  dmtxdecode.c

  **Result:** Initialized DmtxDecode struct

  **Call shape [`dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L771):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize decode struct with default values

  </details>

  **C implementation:** [dmtxdecode.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-28)

  Source: [dmtxdecode.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-19) · [dmtx.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-570) · [LMX adapter: image.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-762)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a7225e271e8875c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:571 (libdmtx: dmtxDecodeCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-571) · [LMX adapter: image.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-762)

- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L668)

  **Call shape [`dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L668):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
  ```

  **C implementation:** [dmtxdecode.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-492)

  Source: [dmtx.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-580) · [LMX adapter: image.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-657) · [dmtx.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-580) · [LMX adapter: image.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-657)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_237c9a7a3cd8cfe4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:580 (libdmtx: dmtxDecodeCreateDiagnostic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-580) · [LMX adapter: image.lm2:657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-657)

- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L521)

  Set decoding behavior property

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L521):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
  ```

  **C implementation:** [dmtxdecode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-96)

  Source: [dmtxdecode.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-88) · [dmtx.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-573) · [LMX adapter: image.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-511)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4f66f7892ad1395e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:573 (libdmtx: dmtxDecodeSetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-573) · [LMX adapter: image.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-511)

- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1057)

  dmtxencode.c

  **Result:** Initialized DmtxEncode struct

  **Call shape [`dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1057):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeCreate()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize encode struct with default values

  </details>

  **C implementation:** [dmtxencode.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-29)

  Source: [dmtxencode.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-24) · [dmtx.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-558) · [LMX adapter: image.lm2:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1050)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_45263ec6cfa2e18e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:559 (libdmtx: dmtxEncodeCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-559) · [LMX adapter: image.lm2:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1050)

- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L729)

  **Call shape [`dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L729):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
  ```

  Source: [dmtx.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-564) · [LMX adapter: image.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-718) · [dmtx.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-564) · [LMX adapter: image.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_15a8f4fbedf8fb5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:564 (libdmtx: dmtxEncodeDataMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-564) · [LMX adapter: image.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-718)

  <a id="scenario-more_data_dmtx_roundtrip"></a>
  **Recover data from a Data Matrix barcode**

  Encode box-42 as a two-dimensional Data Matrix barcode, then locate its region in the generated image. Give the search a two-second time limit.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_libdmtx.lm2"

  DmtxRoundtrip:
      return: int
      run:
          input :[]char "box-42\0"
          encoder :@image\barcode\libdmtx\DmtxEncode image\barcode\dmtxEncodeCreate()
          Standard\assert(encoder != 0)
          Standard\assert(image\barcode\dmtxEncodeDataMatrix(encoder, 6, (cast: (@uchar) @input[0]), DmtxNative\DmtxFalse()) = DmtxNative\DmtxPass())
          decoder :@image\barcode\libdmtx\DmtxDecode image\barcode\dmtxDecodeCreate(encoder\image, 1)
          Standard\assert(decoder != 0)
          limit :image\barcode\libdmtx\DmtxTime image\barcode\dmtxTimeAdd(image\barcode\dmtxTimeNow(), 2000)
          region :@image\barcode\libdmtx\DmtxRegion image\barcode\dmtxRegionFindNext(decoder, @limit)
          Standard\assert(region != 0)
          message :@image\barcode\libdmtx\DmtxMessage image\barcode\dmtxDecodeMatrixRegion(decoder, region, DmtxNative\DmtxUndefined())
          Standard\assert(message != 0 && message\outputIdx = 6 && Standard\memcmp(message\output, @input[0], 6) = 0)
          Standard\assert(image\barcode\dmtxMessageDestroy(@message) = DmtxNative\DmtxPass())
          Standard\assert(image\barcode\dmtxRegionDestroy(@region) = DmtxNative\DmtxPass())
          Standard\assert(image\barcode\dmtxDecodeDestroy(@decoder) = DmtxNative\DmtxPass())
          Standard\assert(image\barcode\dmtxEncodeDestroy(@encoder) = DmtxNative\DmtxPass())
          Standard\puts("Data Matrix: box-42")
          return: 0
  ```

  Decoding returns exactly the six original bytes. Release the message, region and decoder before the encoder that owns the image.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.lm3&lang=en&ref=main#line-1)

- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L713)

  Convert message into Data Mosaic image

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L713):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1) count how many codewords it would take to encode the whole thing
  2) take ceiling N of codeword count divided by 3
  3) using minimum symbol size that can accomodate N codewords:
  4) create several barcodes over iterations of increasing numbers of
  input codewords until you go one too far
  5) if codewords remain after filling R, G, and B barcodes then go back
  to 3 and try with next larger size
  6) take the 3 different images you created and write out a new barcode

  </details>

  **C implementation:** [dmtxencode.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-282)

  Source: [dmtxencode.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-263) · [dmtx.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-568) · [LMX adapter: image.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-702)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_01b5a759f523a2c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:568 (libdmtx: dmtxEncodeDataMosaic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-568) · [LMX adapter: image.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-702)

- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1159)

  Deinitialize encode struct

  **Result:** void

  **Call shape [`dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1159):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
  ```

  **C implementation:** [dmtxencode.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-67)

  Source: [dmtxencode.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-61) · [dmtx.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-560) · [LMX adapter: image.lm2:1152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1152)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4aa440bacc989740).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:560 (libdmtx: dmtxEncodeDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-560) · [LMX adapter: image.lm2:1152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1152)

- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L682)

  Get encoding behavior property

  **Result:** value

  **Call shape [`dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L682):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
  ```

  <a id="worked-capi_95e595b61076b3d5"></a>
  **LMX example · `dmtxEncodeGetProp`**

  Compare the result of `dmtxEncodeGetProp` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxEncodeGetProp(enc prop)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dmtxencode.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-144)

  Source: [dmtxencode.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-137) · [dmtx.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-562) · [LMX adapter: image.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-673)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_95e595b61076b3d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:562 (libdmtx: dmtxEncodeGetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-562) · [LMX adapter: image.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-673)

- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L697)

  Set encoding behavior property

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L697):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
  ```

  **C implementation:** [dmtxencode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-96)

  Source: [dmtxencode.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-88) · [dmtx.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-561) · [LMX adapter: image.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-687)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_488b76f6bd9ac52d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:561 (libdmtx: dmtxEncodeSetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-561) · [LMX adapter: image.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-687)

- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1029)

  dmtximage.c

  **Result:** XXX

  **Call shape [`dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1029):**

  ```lm2
  image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  XXX

  </details>

  **C implementation:** [dmtximage.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-63)

  Source: [dmtximage.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-57) · [dmtx.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-596) · [LMX adapter: image.lm2:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1018)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_947bfe090bc035c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:597 (libdmtx: dmtxImageCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-597) · [LMX adapter: image.lm2:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1018)

- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L812)

  Returns pixel offset for image

  **Result:** pixel byte offset

  **Call shape [`dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L812):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
  ```

  **C implementation:** [dmtximage.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-255)

  Source: [dmtximage.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-247) · [dmtx.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-602) · [LMX adapter: image.lm2:802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-802)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a5d2a99909236144).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:602 (libdmtx: dmtxImageGetByteOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-602) · [LMX adapter: image.lm2:802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-802)

- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L784)

  **Call shape [`dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L784):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
  ```

  **C implementation:** [dmtximage.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-168)

  Source: [dmtx.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-599) · [LMX adapter: image.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-776) · [dmtx.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-599) · [LMX adapter: image.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-776)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9bc446ebcad97666).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:599 (libdmtx: dmtxImageSetChannel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-599) · [LMX adapter: image.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-776)

- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L843)

  **Call shape [`dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L843):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  **C implementation:** [dmtximage.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-319)

  Source: [dmtx.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-604) · [LMX adapter: image.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-833) · [dmtx.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-604) · [LMX adapter: image.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-833)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f573d7f515c0e254).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:604 (libdmtx: dmtxImageSetPixelValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-604) · [LMX adapter: image.lm2:833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-833)

- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L798)

  Set image property

  **Result:** image width

  **Call shape [`dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L798):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
  ```

  **C implementation:** [dmtximage.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-190)

  Source: [dmtximage.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-184) · [dmtx.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-600) · [LMX adapter: image.lm2:788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-788)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4ca0dafc5897e3fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:600 (libdmtx: dmtxImageSetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-600) · [LMX adapter: image.lm2:788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-788)

- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L281)

  dmtxmessage.c

  **Result:** Address of allocated memory

  **Call shape [`dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L281):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocate memory for message

  </details>

  **C implementation:** [dmtxmessage.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-24)

  Source: [dmtxmessage.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-17) · [dmtx.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-592) · [LMX adapter: image.lm2:273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-273)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c93e7f2e99869a44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:593 (libdmtx: dmtxMessageCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-593) · [LMX adapter: image.lm2:273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-273)

- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1099)

  dmtxregion.c

  **Result:** Initialized DmtxRegion struct

  **Call shape [`dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1099):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionCreate(input_reg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create copy of existing region struct

  </details>

  **C implementation:** [dmtxregion.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-26)

  Source: [dmtxregion.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-20) · [dmtx.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-582) · [LMX adapter: image.lm2:1092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1092)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4855e518f2adc86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:583 (libdmtx: dmtxRegionCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-583) · [LMX adapter: image.lm2:1092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1092)

<a id="purpose-decoding"></a>
## Code recognition

Recognition locates a code region in the image, determines its geometry and decodes the payload. Keep the image alive while the decoder and detected regions use it.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg`, `msg` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `sizeIdx`, `fix` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1147)

  Deinitialize decode struct

  **Result:** void

  **Call shape [`dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1147):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
  ```

  **C implementation:** [dmtxdecode.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-73)

  Source: [dmtxdecode.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-67) · [dmtx.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-572) · [LMX adapter: image.lm2:1140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1140)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d1c1dbd849b3b6ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:572 (libdmtx: dmtxDecodeDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-572) · [LMX adapter: image.lm2:1140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1140)

- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L549)

  Returns xxx

  **Result:** Scaled pixel offset

  **Call shape [`dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L549):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
  ```

  **C implementation:** [dmtxdecode.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-205)

  Source: [dmtxdecode.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-197) · [dmtx.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-575) · [LMX adapter: image.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-539)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_34ad71dea0863802).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:575 (libdmtx: dmtxDecodeGetCache)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-575) · [LMX adapter: image.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-539)

- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L565)

  **Call shape [`dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L565):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
  ```

  **C implementation:** [dmtxdecode.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-228)

  Source: [dmtx.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-576) · [LMX adapter: image.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-554) · [dmtx.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-576) · [LMX adapter: image.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-554)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_68c8e11bf2195c81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:576 (libdmtx: dmtxDecodeGetPixelValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-576) · [LMX adapter: image.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-554)

- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L506)

  Get decoding behavior property

  **Result:** value

  **Call shape [`dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L506):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
  ```

  <a id="worked-capi_13f85e5700306751"></a>
  **LMX example · `dmtxDecodeGetProp`**

  Compare the result of `dmtxDecodeGetProp` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxDecodeGetProp(dec prop)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dmtxdecode.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-159)

  Source: [dmtxdecode.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-152) · [dmtx.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-574) · [LMX adapter: image.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-497)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_13f85e5700306751).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:574 (libdmtx: dmtxDecodeGetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-574) · [LMX adapter: image.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-497)

- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L611)

  Convert fitted Data Matrix region into a decoded message

  **Result:** Decoded message

  **Call shape [`dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L611):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
  ```

  **C implementation:** [dmtxdecode.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-331)

  Source: [dmtxdecode.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-323) · [dmtx.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-577) · [LMX adapter: image.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-599)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_eda68b000bd64755).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:577 (libdmtx: dmtxDecodeMatrixRegion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-577) · [LMX adapter: image.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-599)

- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L621)

  Convert fitted Data Mosaic region into a decoded message

  **Result:** Decoded message

  **Call shape [`dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L621):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
  ```

  **C implementation:** [dmtxdecode.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-428)

  Source: [dmtxdecode.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-420) · [dmtx.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-579) · [LMX adapter: image.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-599)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1773d0f0bb1828b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:579 (libdmtx: dmtxDecodeMosaicRegion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-579) · [LMX adapter: image.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-599)

- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L415)

  Ripped out a part of dmtxDecodeMatrixRegion function to this one to parse own array

  **Result:** Decoded message (msg pointer) or NULL in case of failure.

  **Call shape [`dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L415):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: You should reaffect msg with the result of this call
  since a NULL result means msg gets freed and should not be used anymore.
  ex: msg = dmtxDecodePopulatedArray(sizeidx, msg, fix);

  </details>

  **C implementation:** [dmtxdecode.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-382)

  Source: [dmtxdecode.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-371) · [dmtx.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-578) · [LMX adapter: image.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_50075891edf00b90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:578 (libdmtx: dmtxDecodePopulatedArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-578) · [LMX adapter: image.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-403)

- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L535)

  Scan individual pixel for presence of barcode edge

  **Result:** Detected region (if any)

  **Call shape [`dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L535):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
  ```

  **C implementation:** [dmtxregion.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-147)

  Source: [dmtxregion.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-140) · [dmtx.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-587) · [LMX adapter: image.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-525)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a9b465d6566b0973).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:587 (libdmtx: dmtxRegionScanPixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-587) · [LMX adapter: image.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-525)

<a id="purpose-results"></a>
## Data and recognition results

A message holds decoded bytes; a region describes the detected symbol’s position and geometry. Read each result before releasing its owning object.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Symbol-size index, requested attribute and data-block index. |
| `mapping`, `row`, `col`, `rows`, `cols` | Symbol-module map, module coordinates and map dimensions. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L269)

  Retrieve data size for a specific symbol size and block number

  **Result:** Attribute value

  **Call shape [`dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L269):**

  ```lm2
  image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
  ```

  <a id="worked-capi_1ae0e69ff7a5d2c0"></a>
  **LMX example · `dmtxGetBlockDataSize`**

  Compare the result of `dmtxGetBlockDataSize` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx blockIdx)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [dmtxsymbol.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-148)

  Source: [dmtxsymbol.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-141) · [dmtx.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-644) · [LMX adapter: image.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-261)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1ae0e69ff7a5d2c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:644 (libdmtx: dmtxGetBlockDataSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-644) · [LMX adapter: image.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-261)

- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L245)

  Retrieve property based on symbol size

  **Result:** Attribute value

  **Call shape [`dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L245):**

  ```lm2
  image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
  ```

  **C implementation:** [dmtxsymbol.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-47)

  Source: [dmtxsymbol.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-40) · [dmtx.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-643) · [LMX adapter: image.lm2:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-237)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_331e3a548b20198f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:643 (libdmtx: dmtxGetSymbolAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-643) · [LMX adapter: image.lm2:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-237)

- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L874)

  dmtxsymbol.c

  **Call shape [`dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L874):**

  ```lm2
  image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  receives symbol row and col and returns status
  DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff)
  DmtxModuleAssigned
  DmtxModuleVisited
  DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment)
  row and col are expressed in symbol coordinates, so (0,0) is the intersection of the "L"

  </details>

  **C implementation:** [dmtxplacemod.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=en#line-26)

  Source: [dmtxplacemod.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=en#line-17) · [dmtx.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-641) · [LMX adapter: image.lm2:864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-864)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c04bec1efa55465d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:642 (libdmtx: dmtxSymbolModuleStatus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-642) · [LMX adapter: image.lm2:864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-864)

- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L257)

  Retrieve symbol index from rows and columns

  **Result:** sizeIdx value

  **Call shape [`getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L257):**

  ```lm2
  image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
  ```

  **C implementation:** [dmtxsymbol.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-26)

  Source: [dmtxsymbol.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-19) · [dmtx.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-645) · [LMX adapter: image.lm2:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-249)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b51ca44463021d88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:645 (libdmtx: getSizeIdxFromSymbolDimension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-645) · [LMX adapter: image.lm2:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-249)

<a id="purpose-configuration"></a>
## Images, options and resources

An image is described by pixel storage, dimensions and channel layout. Geometry helpers operate on vectors, rays and matrices used to locate and transform the code region.

<a id="family-configuration-vectors"></a>
### Vectors and distances

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `v`, `v1`, `v2` | One vector or a pair of input vectors. Normalization modifies its vector. |
| `vOut` | Destination vector for an arithmetic result. |
| `s` | Scalar vector multiplier. |

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L988)

  **Call shape [`dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L988):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
  ```

  **C implementation:** [dmtxvector2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-35)

  Source: [dmtx.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-610) · [LMX adapter: image.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-980) · [dmtx.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-610) · [LMX adapter: image.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-980)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_452f2bfc5acdc409).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:610 (libdmtx: dmtxVector2Add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-610) · [LMX adapter: image.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-980)

- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L955)

  dmtxvector2.c

  **Call shape [`dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L955):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
  ```

  **C implementation:** [dmtxvector2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-22)

  Source: [dmtx.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-608) · [LMX adapter: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947) · [dmtx.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-609) · [LMX adapter: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_91c7ef2a7ef6cfcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:609 (libdmtx: dmtxVector2AddTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-609) · [LMX adapter: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947)

- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1120)

  **Call shape [`dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1120):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
  ```

  **C implementation:** [dmtxvector2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-97)

  Source: [dmtx.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-615) · [LMX adapter: image.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1114) · [dmtx.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-615) · [LMX adapter: image.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1114)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c7c79190f6c24956).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:615 (libdmtx: dmtxVector2Cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-615) · [LMX adapter: image.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1114)

- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1126)

  **Call shape [`dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1126):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
  ```

  **C implementation:** [dmtxvector2.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-126)

  Source: [dmtx.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-617) · [LMX adapter: image.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1114) · [dmtx.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-617) · [LMX adapter: image.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1114)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_0bf5c967c78049b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:617 (libdmtx: dmtxVector2Dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-617) · [LMX adapter: image.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1114)

- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1135)

  **Call shape [`dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1135):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Mag(input_v)
  ```

  **C implementation:** [dmtxvector2.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-136)

  Source: [dmtx.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-618) · [LMX adapter: image.lm2:1130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1130) · [dmtx.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-618) · [LMX adapter: image.lm2:1130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_8ce0865f63ab68ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:618 (libdmtx: dmtxVector2Mag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-618) · [LMX adapter: image.lm2:1130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1130)

- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1109)

  **Call shape [`dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1109):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Norm(input_v)
  ```

  <a id="worked-capi_9dba7c51be2d0216"></a>
  **LMX example · `dmtxVector2Norm`**

  The vector edge along a barcode has components 3 and 4. Normalize it to unit length.

  ```lm2
  original :double image\barcode\libdmtx\dmtxVector2Norm(edge)
  usable :int (original > 0.0)
  ```

  The function returns the original length of 5. The vector now holds 0.6 and 0.8.

  **C implementation:** [dmtxvector2.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-107)

  Source: [dmtx.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-616) · [LMX adapter: image.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1104) · [dmtx.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-616) · [LMX adapter: image.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1104)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9dba7c51be2d0216).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:616 (libdmtx: dmtxVector2Norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-616) · [LMX adapter: image.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1104)

- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L975)

  **Call shape [`dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L975):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
  ```

  **C implementation:** [dmtxvector2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-85)

  Source: [dmtx.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-614) · [LMX adapter: image.lm2:966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-966) · [dmtx.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-614) · [LMX adapter: image.lm2:966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-966)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_665ebd17ac428e67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:614 (libdmtx: dmtxVector2Scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-614) · [LMX adapter: image.lm2:966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-966)

- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L900)

  **Call shape [`dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L900):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
  ```

  **C implementation:** [dmtxvector2.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-72)

  Source: [dmtx.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-613) · [LMX adapter: image.lm2:893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-893) · [dmtx.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-613) · [LMX adapter: image.lm2:893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-893)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_11042d47fc00b341).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:613 (libdmtx: dmtxVector2ScaleBy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-613) · [LMX adapter: image.lm2:893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-893)

- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L995)

  **Call shape [`dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L995):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
  ```

  **C implementation:** [dmtxvector2.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-60)

  Source: [dmtx.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-612) · [LMX adapter: image.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-980) · [dmtx.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-612) · [LMX adapter: image.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-980)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_695b6186a4d543bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:612 (libdmtx: dmtxVector2Sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-612) · [LMX adapter: image.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-980)

- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L961)

  **Call shape [`dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L961):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
  ```

  **C implementation:** [dmtxvector2.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-47)

  Source: [dmtx.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-611) · [LMX adapter: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947) · [dmtx.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-611) · [LMX adapter: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f50f96545e23eaa0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:611 (libdmtx: dmtxVector2SubFrom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-611) · [LMX adapter: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-947)

<a id="example-capi_8ce0865f63ab68ef"></a>
#### LMX example · `dmtxVector2Mag`

The end of an image edge lies 3 pixels to the right and 4 below its start. Store both offsets in a vector.

```lm2
EdgeLength:
    const: edge :@image\barcode\libdmtx\DmtxVector2
    return: double
    run:
        return: image\barcode\libdmtx\dmtxVector2Mag(edge)
```

The edge is 5 pixels long. The magnitude combines both directions of motion.

[`dmtxVector2Mag`](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_8ce0865f63ab68ef) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L59)

**Practical examples**

- [Recover data from a Data Matrix barcode](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#scenario-more_data_dmtx_roundtrip)

<a id="family-configuration-matrices"></a>
### Matrices and transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Transform matrices; mOut receives a product, while m is filled by a matrix constructor. |
| `v`, `vIn`, `vOut` | Input and output transform vectors. |
| `angle` | Rotation angle in radians. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Translation, scale, shear and perspective-transform coefficients. |

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L182)

  dmtxmatrix3.c

  **Result:** void

  **Call shape [`dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L182):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy matrix contents

  </details>

  **C implementation:** [dmtxmatrix3.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-24)

  Source: [dmtxmatrix3.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-17) · [dmtx.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-624) · [LMX adapter: image.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c03cec2705390606).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:625 (libdmtx: dmtxMatrix3Copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-625) · [LMX adapter: image.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-175)

- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L213)

  Generate identity transformation matrix

  **Result:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | 0  0  1 |

  Transform "m"
  (doesn't change anything)
  |\
  (0,1)  x----o     +--+ \    (0,1)  x----o
  |    |     |     \          |    |
  |    |     |     /          |    |
  +----*     +--+ /           +----*
  (0,0)     (1,0)      |/     (0,0)     (1,0)

  **Call shape [`dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L213):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
  ```

  **C implementation:** [dmtxmatrix3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-49)

  Source: [dmtxmatrix3.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-29) · [dmtx.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-626) · [LMX adapter: image.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_63649bda649e8012).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:626 (libdmtx: dmtxMatrix3Identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-626) · [LMX adapter: image.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-206)

- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L352)

  Generate side line skew transformation

  **Result:** void

  **Call shape [`dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L352):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
  ```

  **C implementation:** [dmtxmatrix3.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-232)

  Source: [dmtxmatrix3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-223) · [dmtx.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-633) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_15ca52e08d9342b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:633 (libdmtx: dmtxMatrix3LineSkewSide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-633) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L362)

  Generate side line skew transformation (inverse)

  **Result:** void

  **Call shape [`dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L362):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
  ```

  **C implementation:** [dmtxmatrix3.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-251)

  Source: [dmtxmatrix3.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-242) · [dmtx.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-634) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f0facdc64d9636b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:634 (libdmtx: dmtxMatrix3LineSkewSideInv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-634) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L374)

  Generate top line skew transformation

  **Result:** void

  | b1/b0    0    (b1-b0)/(sz*b0) |
  m = |   0    sz/b0         0        |
  |   0      0           1        |

  (sz,b1)  o
  /|    Transform "m"
  / |
  /  |        +--+
  /   |        |  |
  (0,b0)  x    |        |  |
  |    |      +-+  +-+
  (0,sz)  +----+       \    /    (0,sz)  x----o
  |    |        \  /             |    |
  |    |         \/              |    |
  +----+                         +----+
  (0,0)    (sz,0)                (0,0)    (sz,0)

  **Call shape [`dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L374):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
  ```

  **C implementation:** [dmtxmatrix3.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-194)

  Source: [dmtxmatrix3.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-167) · [dmtx.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-631) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d513c255d4a820c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:631 (libdmtx: dmtxMatrix3LineSkewTop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-631) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L384)

  Generate top line skew transformation (inverse)

  **Result:** void

  **Call shape [`dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L384):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
  ```

  **C implementation:** [dmtxmatrix3.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-213)

  Source: [dmtxmatrix3.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-204) · [dmtx.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-632) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_dfe68026b2ed4295).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:632 (libdmtx: dmtxMatrix3LineSkewTopInv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-632) · [LMX adapter: image.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-342)

- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L202)

  Multiply two matrices to create a third

  **Result:** void

  **Call shape [`dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L202):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
  ```

  **C implementation:** [dmtxmatrix3.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-269)

  Source: [dmtxmatrix3.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-261) · [dmtx.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-635) · [LMX adapter: image.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3af9503dcb229e93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:635 (libdmtx: dmtxMatrix3Multiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-635) · [LMX adapter: image.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-194)

- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L190)

  Multiply two matrices in place

  **Result:** void

  **Call shape [`dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L190):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
  ```

  **C implementation:** [dmtxmatrix3.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-292)

  Source: [dmtxmatrix3.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-285) · [dmtx.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-636) · [LMX adapter: image.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ee11bca1f4f5cc1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:636 (libdmtx: dmtxMatrix3MultiplyBy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-636) · [LMX adapter: image.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-175)

- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L220)

  Print matrix contents to STDOUT

  **Result:** void

  **Call shape [`dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L220):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Print(input_m)
  ```

  <a id="worked-capi_a127f70923637aac"></a>
  **LMX example · `dmtxMatrix3Print`**

  Count calls to `dmtxMatrix3Print` while processing the next item.

  ```lm2
  if: hasItem
      image\barcode\libdmtx\dmtxMatrix3Print(m)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [dmtxmatrix3.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-349)

  Source: [dmtxmatrix3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-343) · [dmtx.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-639) · [LMX adapter: image.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a127f70923637aac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:639 (libdmtx: dmtxMatrix3Print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-639) · [LMX adapter: image.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-206)

- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L295)

  Generate rotate transformation

  **Result:** void

  |  cos(a)  sin(a)  0 |
  m = | -sin(a)  cos(a)  0 |
  |  0       0       1 |
  o
  Transform "m"      /   `
  ___         /       `
  (0,1)  x----o      |/   \       x          *  (cos(a),sin(a))
  |    |      '--   |       `        /
  |    |        ___/          `    /  a
  +----*                        `+  - - - - - -
  (0,0)     (1,0)                     (0,0)

  **Call shape [`dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L295):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
  ```

  **C implementation:** [dmtxmatrix3.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-105)

  Source: [dmtxmatrix3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-85) · [dmtx.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-628) · [LMX adapter: image.lm2:286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_75bcf077e25771d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:628 (libdmtx: dmtxMatrix3Rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-628) · [LMX adapter: image.lm2:286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-286)

- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L323)

  Generate scale transformation matrix

  **Result:** void

  | sx 0  0 |
  m = | 0  sy 0 |
  | 0  0  1 |

  Transform "m"
  _____     (0,sy)  x-------o (sx,sy)
  \   |             |       |
  (0,1)  x----o       /   |      (0,1)  +----+  |
  |    |      /  /\|             |    |  |
  |    |      \ /                |    |  |
  +----*       `                 +----+--*
  (0,0)     (1,0)                (0,0)            (sx,0)

  **Call shape [`dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L323):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
  ```

  **C implementation:** [dmtxmatrix3.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-141)

  Source: [dmtxmatrix3.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-119) · [dmtx.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-629) · [LMX adapter: image.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_43c2b81dd4cc312e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:629 (libdmtx: dmtxMatrix3Scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-629) · [LMX adapter: image.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-313)

- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L309)

  Generate shear transformation matrix

  **Result:** void

  | 0    shy  0 |
  m = | shx  0    0 |
  | 0    0    1 |

  **Call shape [`dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L309):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
  ```

  **C implementation:** [dmtxmatrix3.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-160)

  Source: [dmtxmatrix3.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-148) · [dmtx.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-630) · [LMX adapter: image.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_68ed74521f21ea13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:630 (libdmtx: dmtxMatrix3Shear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-630) · [LMX adapter: image.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-300)

- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L337)

  Generate translate transformation matrix

  **Result:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | tx ty 1 |

  Transform "m"
  _____    (tx,1+ty)  x----o  (1+tx,1+ty)
  \   |               |    |
  (0,1)  x----o       /   |      (0,1)  +-|--+ |
  |    |      /  /\|             | +----*  (1+tx,ty)
  |    |      \ /                |    |
  +----*       `                 +----+
  (0,0)     (1,0)                (0,0)     (1,0)

  **Call shape [`dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L337):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
  ```

  **C implementation:** [dmtxmatrix3.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-78)

  Source: [dmtxmatrix3.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-57) · [dmtx.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-627) · [LMX adapter: image.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_36d1c3c63166b090).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:627 (libdmtx: dmtxMatrix3Translate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-627) · [LMX adapter: image.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-327)

- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L915)

  Multiply vector and matrix

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L915):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
  ```

  **C implementation:** [dmtxmatrix3.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-308)

  Source: [dmtxmatrix3.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-300) · [dmtx.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-637) · [LMX adapter: image.lm2:905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-905)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_74bde690f89d3b5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:637 (libdmtx: dmtxMatrix3VMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-637) · [LMX adapter: image.lm2:905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-905)

- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L888)

  Multiply vector and matrix in place

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L888):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
  ```

  **C implementation:** [dmtxmatrix3.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-332)

  Source: [dmtxmatrix3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-325) · [dmtx.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-638) · [LMX adapter: image.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-879)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f8603487c9610a5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:638 (libdmtx: dmtxMatrix3VMultiplyBy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-638) · [LMX adapter: image.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-879)

<a id="family-configuration-time"></a>
### Search time limits

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `t`, `msec` | Base time and milliseconds to add. |
| `timeout` | Search deadline. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L398)

  Add milliseconds to time t

  **Result:** Adjusted time

  **Call shape [`dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L398):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
  ```

  **C implementation:** [dmtxtime.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-109)

  Source: [dmtxtime.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-102) · [dmtx.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-555) · [LMX adapter: image.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_47222952ff8675e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:555 (libdmtx: dmtxTimeAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-555) · [LMX adapter: image.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-389)

- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L232)

  Determine whether the received timeout has been exceeded

  **Result:** 1 (true) | 0 (false)

  **Call shape [`dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L232):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
  ```

  <a id="worked-capi_349fde8f40c73756"></a>
  **LMX example · `dmtxTimeExceeded`**

  Compare the result of `dmtxTimeExceeded` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxTimeExceeded(timeout)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dmtxtime.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-138)

  Source: [dmtxtime.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-132) · [dmtx.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-556) · [LMX adapter: image.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_349fde8f40c73756).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:556 (libdmtx: dmtxTimeExceeded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-556) · [LMX adapter: image.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-225)

- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1047)

  dmtxtime.c

  **Call shape [`dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1047):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeNow()
  ```

  **C implementation — source variants:** [dmtxtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-30) · [dmtxtime.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-56) · [dmtxtime.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-85)

  Source: [dmtx.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-553) · [LMX adapter: image.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1041) · [dmtx.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-554) · [LMX adapter: image.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1041)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_df5e28a86cfddacc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:554 (libdmtx: dmtxTimeNow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-554) · [LMX adapter: image.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1041)

<a id="family-configuration-image"></a>
### Pixels and image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `img` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `margin` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L744)

  Test whether image contains a coordinate expressed in floating points

  **Result:** DmtxTrue | DmtxFalse

  **Call shape [`dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L744):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
  ```

  **C implementation:** [dmtximage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-387)

  Source: [dmtximage.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-379) · [dmtx.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-606) · [LMX adapter: image.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-734)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c4f56e7c95ae3a32).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:606 (libdmtx: dmtxImageContainsFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-606) · [LMX adapter: image.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-734)

- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L828)

  Test whether image contains a coordinate expressed in integers

  **Result:** DmtxTrue | DmtxFalse

  **Call shape [`dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L828):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
  ```

  **C implementation:** [dmtximage.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-368)

  Source: [dmtximage.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-359) · [dmtx.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-605) · [LMX adapter: image.lm2:817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-817)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4821525b82c4228).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:605 (libdmtx: dmtxImageContainsInt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-605) · [LMX adapter: image.lm2:817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-817)

- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1171)

  Free libdmtx image memory

  **Result:** DmtxFail | DmtxPass

  **Call shape [`dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1171):**

  ```lm2
  image\barcode\libdmtx\dmtxImageDestroy(input_img)
  ```

  **C implementation:** [dmtximage.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-151)

  Source: [dmtximage.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-145) · [dmtx.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-598) · [LMX adapter: image.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1164)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b4b66f24e900201d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:598 (libdmtx: dmtxImageDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-598) · [LMX adapter: image.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1164)

- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L859)

  **Call shape [`dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L859):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  **C implementation:** [dmtximage.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-274)

  Source: [dmtx.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-603) · [LMX adapter: image.lm2:848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-848) · [dmtx.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-603) · [LMX adapter: image.lm2:848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-848)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d9b8083b7747732c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:603 (libdmtx: dmtxImageGetPixelValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-603) · [LMX adapter: image.lm2:848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-848)

- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L758)

  Get image width

  **Result:** image width

  **Call shape [`dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L758):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
  ```

  <a id="worked-capi_dbf5a3fce9eee00e"></a>
  **LMX example · `dmtxImageGetProp`**

  Compare the result of `dmtxImageGetProp` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxImageGetProp(img prop)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dmtximage.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-216)

  Source: [dmtximage.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-210) · [dmtx.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-601) · [LMX adapter: image.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-749)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_dbf5a3fce9eee00e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:601 (libdmtx: dmtxImageGetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-601) · [LMX adapter: image.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-749)

<a id="family-configuration-bytes"></a>
### Byte sequences

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Byte list, source/destination lists, storage and capacity. |
| `length`, `value` | Used byte count and byte to append. |
| `passFail`, `prefix` | Success-status output and diagnostic-print prefix. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L492)

  dmtxbytelist.c

  **Call shape [`dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L492):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
  ```

  **C implementation:** [dmtxbytelist.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-21)

  Source: [dmtx.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-647) · [LMX adapter: image.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-484) · [dmtx.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-648) · [LMX adapter: image.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b9ab17455496c1f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:648 (libdmtx: dmtxByteListBuild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-648) · [LMX adapter: image.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-484)

- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1087)

  **Call shape [`dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1087):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListClear(input_list)
  ```

  **C implementation:** [dmtxbytelist.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-56)

  Source: [dmtx.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-650) · [LMX adapter: image.lm2:1083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1083) · [dmtx.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-650) · [LMX adapter: image.lm2:1083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1083)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3e15c70ff2d76e68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:650 (libdmtx: dmtxByteListClear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-650) · [LMX adapter: image.lm2:1083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1083)

- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L479)

  **Call shape [`dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L479):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
  ```

  **C implementation:** [dmtxbytelist.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-77)

  Source: [dmtx.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-652) · [LMX adapter: image.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-471) · [dmtx.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-652) · [LMX adapter: image.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-471)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1ed4ffd5c707fce5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:652 (libdmtx: dmtxByteListCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-652) · [LMX adapter: image.lm2:471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-471)

- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1079)

  **Call shape [`dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1079):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
  ```

  <a id="worked-capi_be0ed761f58da80f"></a>
  **LMX example · `dmtxByteListHasCapacity`**

  Collect the inputs of `dmtxByteListHasCapacity` in one method description.

  ```lm2
  ReadDmtxByteListHasCapacity:
      list :@image\barcode\libdmtx\DmtxByteList
      return: image\barcode\libdmtx\DmtxBoolean
      run:
          return: image\barcode\libdmtx\dmtxByteListHasCapacity(list)
  ```

  Calling `run` yields a `DmtxBoolean` value that another method of the same input type can receive.

  **C implementation:** [dmtxbytelist.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-67)

  Source: [dmtx.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-651) · [LMX adapter: image.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1074) · [dmtx.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-651) · [LMX adapter: image.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1074)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_be0ed761f58da80f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:651 (libdmtx: dmtxByteListHasCapacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-651) · [LMX adapter: image.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1074)

- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L443)

  **Call shape [`dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L443):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
  ```

  **C implementation:** [dmtxbytelist.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-37)

  Source: [dmtx.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-649) · [LMX adapter: image.lm2:433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-433) · [dmtx.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-649) · [LMX adapter: image.lm2:433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-433)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3e7ebe8bdf05fd6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:649 (libdmtx: dmtxByteListInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-649) · [LMX adapter: image.lm2:433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-433)

- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L455)

  **Call shape [`dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L455):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
  ```

  **C implementation:** [dmtxbytelist.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-119)

  Source: [dmtx.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-654) · [LMX adapter: image.lm2:448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-448) · [dmtx.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-654) · [LMX adapter: image.lm2:448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-448)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a6566c49f31763b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:654 (libdmtx: dmtxByteListPop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-654) · [LMX adapter: image.lm2:448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-448)

- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L466)

  **Call shape [`dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L466):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
  ```

  **C implementation:** [dmtxbytelist.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-131)

  Source: [dmtx.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-655) · [LMX adapter: image.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-460) · [dmtx.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-655) · [LMX adapter: image.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-460)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ae9ccc1d5c893b30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:655 (libdmtx: dmtxByteListPrint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-655) · [LMX adapter: image.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-460)

- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L428)

  **Call shape [`dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L428):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
  ```

  **C implementation:** [dmtxbytelist.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-101)

  Source: [dmtx.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-653) · [LMX adapter: image.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-420) · [dmtx.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-653) · [LMX adapter: image.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-420)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_92b20e13cda773b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:653 (libdmtx: dmtxByteListPush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-653) · [LMX adapter: image.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-420)

<a id="family-configuration-rays"></a>
### Rays and distances

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `r`, `p0`, `p1` | Ray, or two rays whose intersection is sought. |
| `q`, `point` | Point used for distance measurement, or output point on the ray. |
| `t` | Position parameter along the ray. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1007)

  **Call shape [`dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1007):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
  ```

  **C implementation:** [dmtxvector2.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-161)

  Source: [dmtx.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-620) · [LMX adapter: image.lm2:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1000) · [dmtx.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-620) · [LMX adapter: image.lm2:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1000)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_61cb6c7fffd4bddf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:620 (libdmtx: dmtxDistanceAlongRay2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-620) · [LMX adapter: image.lm2:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1000)

- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1013)

  **Call shape [`dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1013):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
  ```

  <a id="worked-capi_9bf6be919f125d2d"></a>
  **LMX example · `dmtxDistanceFromRay2`**

  Measure how far the result of `dmtxDistanceFromRay2` lies from `reference`.

  ```lm2
  double:
      observed := image\barcode\libdmtx\dmtxDistanceFromRay2(r q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [dmtxvector2.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-146)

  Source: [dmtx.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-619) · [LMX adapter: image.lm2:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1000) · [dmtx.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-619) · [LMX adapter: image.lm2:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1000)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9bf6be919f125d2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:619 (libdmtx: dmtxDistanceFromRay2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-619) · [LMX adapter: image.lm2:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1000)

- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L929)

  **Call shape [`dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L929):**

  ```lm2
  image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
  ```

  **C implementation:** [dmtxvector2.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-200)

  Source: [dmtx.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-622) · [LMX adapter: image.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-920) · [dmtx.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-622) · [LMX adapter: image.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-920)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9606d7e6aba6cb83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:622 (libdmtx: dmtxPointAlongRay2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-622) · [LMX adapter: image.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-920)

- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L942)

  **Call shape [`dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L942):**

  ```lm2
  image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
  ```

  **C implementation:** [dmtxvector2.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-180)

  Source: [dmtx.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-621) · [LMX adapter: image.lm2:934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-934) · [dmtx.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-621) · [LMX adapter: image.lm2:934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-934)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4a228293a0a310b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:621 (libdmtx: dmtxRay2Intersect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-621) · [LMX adapter: image.lm2:934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-934)

<a id="family-configuration-regions"></a>
### Code-region search and geometry

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg` | Decoder and detected region. |
| `p00`, `p01`, `p10`, `p11` | Region corners used to update its geometry. |
| `timeout`, `constraint` | Time limit or deterministic search-work limit. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1195)

  Destroy region struct

  **Result:** void

  **Call shape [`dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1195):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
  ```

  <a id="worked-capi_447baded7695bb22"></a>
  **LMX example · `dmtxRegionDestroy`**

  Collect the inputs of `dmtxRegionDestroy` in one method description.

  ```lm2
  ReadDmtxRegionDestroy:
      reg :@@image\barcode\libdmtx\DmtxRegion
      return: image\barcode\libdmtx\DmtxPassFail
      run:
          return: image\barcode\libdmtx\dmtxRegionDestroy(reg)
  ```

  Calling `run` yields a `DmtxPassFail` value that another method of the same input type can receive.

  **C implementation:** [dmtxregion.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-45)

  Source: [dmtxregion.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-39) · [dmtx.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-584) · [LMX adapter: image.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1188)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_447baded7695bb22).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:584 (libdmtx: dmtxRegionDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-584) · [LMX adapter: image.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1188)

- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L652)

  Find next barcode region

  **Result:** Detected region (if found)

  **Call shape [`dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L652):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
  ```

  **C implementation:** [dmtxregion.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-64)

  Source: [dmtxregion.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-57) · [dmtx.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-585) · [LMX adapter: image.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-643)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ef01c140b85f1eb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:585 (libdmtx: dmtxRegionFindNext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-585) · [LMX adapter: image.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-643)

- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L638)

  Find next barcode region

  **Result:** Detected region (if found)

  **Call shape [`dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L638):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
  ```

  **C implementation:** [dmtxregion.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-94)

  Source: [dmtxregion.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-81) · [dmtx.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-586) · [LMX adapter: image.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_259cd10453e5291b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:586 (libdmtx: dmtxRegionFindNextDeterministic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-586) · [LMX adapter: image.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-626)

- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L594)

  **Call shape [`dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L594):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
  ```

  **C implementation:** [dmtxregion.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-427)

  Source: [dmtx.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-588) · [LMX adapter: image.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-582) · [dmtx.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-588) · [LMX adapter: image.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-582)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a703e3047da0d579).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:588 (libdmtx: dmtxRegionUpdateCorners)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-588) · [LMX adapter: image.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-582)

- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L577)

  **Call shape [`dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L577):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
  ```

  **C implementation:** [dmtxregion.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-530)

  Source: [dmtx.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-590) · [LMX adapter: image.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-570) · [dmtx.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-590) · [LMX adapter: image.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-570)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_e00a28cafb3bb6ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:590 (libdmtx: dmtxRegionUpdateXfrms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-590) · [LMX adapter: image.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-570)

<a id="family-configuration-message"></a>
### Message storage and decoder properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `msg` | Data Matrix message to release or inspect for reader-programming data. The version query takes no arguments. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1038)

  **Call shape [`dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1038):**

  ```lm2
  image\barcode\libdmtx\dmtxHasReaderProgramming()
  ```

  **C implementation:** [dmtx.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-95)

  Source: [dmtx.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-658) · [LMX adapter: image.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1033)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_42365e4ea50f203a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:658 (libdmtx: dmtxHasReaderProgramming)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-658) · [LMX adapter: image.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1033)

- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1183)

  Free memory previously allocated for message

  **Result:** void

  **Call shape [`dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1183):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
  ```

  **C implementation:** [dmtxmessage.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-81)

  Source: [dmtxmessage.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-75) · [dmtx.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-594) · [LMX adapter: image.lm2:1176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1176)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_927a26ee470651e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:594 (libdmtx: dmtxMessageDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-594) · [LMX adapter: image.lm2:1176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1176)

- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1069)

  Use #include to merge the individual .c source files into a single combined file during preprocessing. This allows the project to be organized in files of like-functionality while still keeping a clean namespace. Specifically, internal functions can be static without losing the ability to access them "externally" from the other source files in this list.

  **Call shape [`dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1069):**

  ```lm2
  image\barcode\libdmtx\dmtxVersion()
  ```

  <a id="worked-capi_55b1ffb777e83f32"></a>
  **LMX example · `dmtxVersion`**

  Save the address returned by `dmtxVersion` and check it before accessing the data.

  ```lm2
  address :@char image\barcode\libdmtx\dmtxVersion()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [dmtx.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-89)

  Source: [dmtx.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-55) · [dmtx.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-657) · [LMX adapter: image.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1060)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_55b1ffb777e83f32).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [C source: dmtx.h:657 (libdmtx: dmtxVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=en#line-657) · [LMX adapter: image.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1060)

[All operator groups](../operators.en.md)
