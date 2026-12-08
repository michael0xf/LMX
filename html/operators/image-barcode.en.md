# Barcodes

Barcodes — the libdmtx library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\barcode`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libdmtx | [Help](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L31) | Encode and decode Data Matrix symbols and use the supporting two-dimensional geometry routines. |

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

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L809)

  dmtxdecode.c

  **Result:** Initialized DmtxDecode struct

  **Call shape [`dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L809):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-28)

  Source: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a7225e271e8875c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571)

- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L704)

  **Call shape [`dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L704):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-492)

  Source: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580) · [dmtx.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_237c9a7a3cd8cfe4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeCreateDiagnostic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)

- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L552)

  Set decoding behavior property

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L552):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-96)

  Source: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4f66f7892ad1395e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)

- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1112)

  dmtxencode.c

  **Result:** Initialized DmtxEncode struct

  **Call shape [`dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1112):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeCreate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dmtxencode.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-29)

  Source: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_45263ec6cfa2e18e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)

- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L766)

  **Call shape [`dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L766):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564) · [dmtx.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_15a8f4fbedf8fb5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeDataMatrix](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)

- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L750)

  Convert message into Data Mosaic image

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L750):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxencode.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-282)

  Source: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_01b5a759f523a2c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeDataMosaic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)

- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1215)

  Deinitialize encode struct

  **Result:** void

  **Call shape [`dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1215):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxencode.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-67)

  Source: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4aa440bacc989740).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)

- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L718)

  Get encoding behavior property

  **Result:** value

  **Call shape [`dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L718):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxencode.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-144)

  Source: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_95e595b61076b3d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)

- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L734)

  Set encoding behavior property

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L734):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxencode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=en#line-96)

  Source: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_488b76f6bd9ac52d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxEncodeSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)

- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1084)

  dmtximage.c

  **Result:** XXX

  **Call shape [`dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1084):**

  ```lm2
  image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-63)

  Source: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_947bfe090bc035c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597)

- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L853)

  Returns pixel offset for image

  **Result:** pixel byte offset

  **Call shape [`dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L853):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-255)

  Source: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a5d2a99909236144).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageGetByteOffset](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)

- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L823)

  **Call shape [`dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L823):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-168)

  Source: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599) · [dmtx.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9bc446ebcad97666).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageSetChannel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)

- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L889)

  **Call shape [`dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L889):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-319)

  Source: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604) · [dmtx.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f573d7f515c0e254).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageSetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)

- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L838)

  Set image property

  **Result:** image width

  **Call shape [`dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L838):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-190)

  Source: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_4ca0dafc5897e3fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageSetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)

- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L307)

  dmtxmessage.c

  **Result:** Address of allocated memory

  **Call shape [`dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L307):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmessage.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-24)

  Source: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c93e7f2e99869a44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMessageCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593)

- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1154)

  dmtxregion.c

  **Result:** Initialized DmtxRegion struct

  **Call shape [`dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1154):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionCreate(input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-26)

  Source: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4855e518f2adc86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionCreate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583)

<a id="purpose-decoding"></a>
## Code recognition

Recognition locates a code region in the image, determines its geometry and decodes the payload. Keep the image alive while the decoder and detected regions use it.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg`, `msg` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `sizeIdx`, `fix` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1203)

  Deinitialize decode struct

  **Result:** void

  **Call shape [`dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1203):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-73)

  Source: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d1c1dbd849b3b6ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)

- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L582)

  Returns xxx

  **Result:** Scaled pixel offset

  **Call shape [`dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L582):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-205)

  Source: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_34ad71dea0863802).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeGetCache](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)

- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L600)

  **Call shape [`dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L600):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-228)

  Source: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576) · [dmtx.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_68c8e11bf2195c81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)

- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L536)

  Get decoding behavior property

  **Result:** value

  **Call shape [`dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L536):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-159)

  Source: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_13f85e5700306751).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)

- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L648)

  Convert fitted Data Matrix region into a decoded message

  **Result:** Decoded message

  **Call shape [`dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L648):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-331)

  Source: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_eda68b000bd64755).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeMatrixRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)

- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L657)

  Convert fitted Data Mosaic region into a decoded message

  **Result:** Decoded message

  **Call shape [`dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L657):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-428)

  Source: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1773d0f0bb1828b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodeMosaicRegion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)

- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L445)

  Ripped out a part of dmtxDecodeMatrixRegion function to this one to parse own array

  **Result:** Decoded message (msg pointer) or NULL in case of failure.

  **Call shape [`dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L445):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxdecode.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=en#line-382)

  Source: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_50075891edf00b90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDecodePopulatedArray](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)

- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L567)

  Scan individual pixel for presence of barcode edge

  **Result:** Detected region (if any)

  **Call shape [`dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L567):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-147)

  Source: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a9b465d6566b0973).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionScanPixel](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)

<a id="purpose-results"></a>
## Data and recognition results

A message holds decoded bytes; a region describes the detected symbol’s position and geometry. Read each result before releasing its owning object.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Symbol-size index, requested attribute and data-block index. |
| `mapping`, `row`, `col`, `rows`, `cols` | Symbol-module map, module coordinates and map dimensions. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L294)

  Retrieve data size for a specific symbol size and block number

  **Result:** Attribute value

  **Call shape [`dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L294):**

  ```lm2
  image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxsymbol.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-148)

  Source: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1ae0e69ff7a5d2c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxGetBlockDataSize](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)

- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L268)

  Retrieve property based on symbol size

  **Result:** Attribute value

  **Call shape [`dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L268):**

  ```lm2
  image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxsymbol.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-47)

  Source: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_331e3a548b20198f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxGetSymbolAttribute](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)

- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L924)

  dmtxsymbol.c

  **Call shape [`dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L924):**

  ```lm2
  image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxplacemod.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=en#line-26)

  Source: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c04bec1efa55465d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxSymbolModuleStatus](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642)

- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L281)

  Retrieve symbol index from rows and columns

  **Result:** sizeIdx value

  **Call shape [`getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L281):**

  ```lm2
  image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxsymbol.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=en#line-26)

  Source: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b51ca44463021d88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: getSizeIdxFromSymbolDimension](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)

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

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L1041)

  **Call shape [`dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L1041):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-35)

  Source: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610) · [dmtx.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_452f2bfc5acdc409).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Add](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)

- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L1007)

  dmtxvector2.c

  **Call shape [`dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L1007):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-22)

  Source: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_91c7ef2a7ef6cfcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2AddTo](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)

- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1176)

  **Call shape [`dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1176):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-97)

  Source: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615) · [dmtx.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c7c79190f6c24956).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Cross](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)

- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1182)

  **Call shape [`dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1182):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-126)

  Source: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617) · [dmtx.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_0bf5c967c78049b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Dot](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)

- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1191)

  **Call shape [`dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1191):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Mag(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-136)

  Source: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618) · [dmtx.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_8ce0865f63ab68ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Mag](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)

- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1164)

  **Call shape [`dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1164):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Norm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-107)

  Source: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616) · [dmtx.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9dba7c51be2d0216).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Norm](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)

- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L1027)

  **Call shape [`dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L1027):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-85)

  Source: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614) · [dmtx.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_665ebd17ac428e67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)

- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L950)

  **Call shape [`dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L950):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-72)

  Source: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613) · [dmtx.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_11042d47fc00b341).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2ScaleBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)

- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L1048)

  **Call shape [`dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L1048):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-60)

  Source: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612) · [dmtx.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_695b6186a4d543bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2Sub](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)

- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L1013)

  **Call shape [`dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L1013):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-47)

  Source: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611) · [dmtx.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f50f96545e23eaa0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVector2SubFrom](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)

<a id="example-capi_8ce0865f63ab68ef"></a>
#### Call template: `image\barcode\dmtxVector2Mag`

The magnitude of vector (3,4) is 5.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\barcode\libdmtx\const_DmtxVector2: v
        return: double
        run:
            return: image\barcode\dmtxVector2Mag(v)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `v` | Readable DmtxVector2 with X=3.0 and Y=4.0. |

The check expects the native result: `5.0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="family-configuration-matrices"></a>
### Matrices and transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Transform matrices; mOut receives a product, while m is filled by a matrix constructor. |
| `v`, `vIn`, `vOut` | Input and output transform vectors. |
| `angle` | Rotation angle in radians. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Translation, scale, shear and perspective-transform coefficients. |

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L112)

  dmtxmatrix3.c

  **Result:** void

  **Call shape [`dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L112):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-24)

  Source: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c03cec2705390606).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Copy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)

- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L145)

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

  **Call shape [`dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L145):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-49)

  Source: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_63649bda649e8012).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Identity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)

- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L383)

  Generate side line skew transformation

  **Result:** void

  **Call shape [`dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L383):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-232)

  Source: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_15ca52e08d9342b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewSide](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)

- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L393)

  Generate side line skew transformation (inverse)

  **Result:** void

  **Call shape [`dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L393):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-251)

  Source: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f0facdc64d9636b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewSideInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)

- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L405)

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

  **Call shape [`dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L405):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-194)

  Source: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d513c255d4a820c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewTop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)

- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L415)

  Generate top line skew transformation (inverse)

  **Result:** void

  **Call shape [`dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L415):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-213)

  Source: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_dfe68026b2ed4295).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3LineSkewTopInv](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)

- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L134)

  Multiply two matrices to create a third

  **Result:** void

  **Call shape [`dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L134):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-269)

  Source: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3af9503dcb229e93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Multiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)

- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L120)

  Multiply two matrices in place

  **Result:** void

  **Call shape [`dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L120):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-292)

  Source: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ee11bca1f4f5cc1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3MultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)

- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L152)

  Print matrix contents to STDOUT

  **Result:** void

  **Call shape [`dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L152):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Print(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-349)

  Source: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a127f70923637aac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Print](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)

- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L321)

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

  **Call shape [`dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L321):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-105)

  Source: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_75bcf077e25771d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Rotate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)

- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L351)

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

  **Call shape [`dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L351):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-141)

  Source: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_43c2b81dd4cc312e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Scale](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)

- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L336)

  Generate shear transformation matrix

  **Result:** void

  | 0    shy  0 |
  m = | shx  0    0 |
  | 0    0    1 |

  **Call shape [`dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L336):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-160)

  Source: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_68ed74521f21ea13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Shear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)

- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L366)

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

  **Call shape [`dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L366):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-78)

  Source: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_36d1c3c63166b090).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3Translate](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)

- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L966)

  Multiply vector and matrix

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L966):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-308)

  Source: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_74bde690f89d3b5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3VMultiply](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)

- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L938)

  Multiply vector and matrix in place

  **Result:** DmtxPass | DmtxFail

  **Call shape [`dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L938):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmatrix3.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=en#line-332)

  Source: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_f8603487c9610a5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMatrix3VMultiplyBy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)

<a id="family-configuration-time"></a>
### Search time limits

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `t`, `msec` | Base time and milliseconds to add. |
| `timeout` | Search deadline. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L429)

  Add milliseconds to time t

  **Result:** Adjusted time

  **Call shape [`dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L429):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxtime.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-109)

  Source: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_47222952ff8675e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxTimeAdd](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)

- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L214)

  Determine whether the received timeout has been exceeded

  **Result:** 1 (true) | 0 (false)

  **Call shape [`dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L214):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxtime.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-138)

  Source: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_349fde8f40c73756).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxTimeExceeded](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)

- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1102)

  dmtxtime.c

  **Call shape [`dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1102):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeNow()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [dmtxtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-30) · [dmtxtime.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-56) · [dmtxtime.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=en#line-85)

  Source: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_df5e28a86cfddacc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxTimeNow](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)

<a id="family-configuration-image"></a>
### Pixels and image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `img` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `margin` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L782)

  Test whether image contains a coordinate expressed in floating points

  **Result:** DmtxTrue | DmtxFalse

  **Call shape [`dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L782):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-387)

  Source: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_c4f56e7c95ae3a32).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageContainsFloat](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)

- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L871)

  Test whether image contains a coordinate expressed in integers

  **Result:** DmtxTrue | DmtxFalse

  **Call shape [`dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L871):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-368)

  Source: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4821525b82c4228).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageContainsInt](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)

- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1227)

  Free libdmtx image memory

  **Result:** DmtxFail | DmtxPass

  **Call shape [`dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1227):**

  ```lm2
  image\barcode\libdmtx\dmtxImageDestroy(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-151)

  Source: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b4b66f24e900201d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)

- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L907)

  **Call shape [`dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L907):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-274)

  Source: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603) · [dmtx.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d9b8083b7747732c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageGetPixelValue](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)

- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L796)

  Get image width

  **Result:** image width

  **Call shape [`dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L796):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtximage.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=en#line-216)

  Source: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_dbf5a3fce9eee00e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxImageGetProp](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)

<a id="family-configuration-bytes"></a>
### Byte sequences

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Byte list, source/destination lists, storage and capacity. |
| `length`, `value` | Used byte count and byte to append. |
| `passFail`, `prefix` | Success-status output and diagnostic-print prefix. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L522)

  dmtxbytelist.c

  **Call shape [`dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L522):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-21)

  Source: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_b9ab17455496c1f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListBuild](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)

- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1142)

  **Call shape [`dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1142):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListClear(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-56)

  Source: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650) · [dmtx.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3e15c70ff2d76e68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListClear](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)

- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L509)

  **Call shape [`dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L509):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-77)

  Source: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652) · [dmtx.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_1ed4ffd5c707fce5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListCopy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)

- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1134)

  **Call shape [`dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1134):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-67)

  Source: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651) · [dmtx.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L651)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_be0ed761f58da80f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListHasCapacity](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)

- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L473)

  **Call shape [`dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L473):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-37)

  Source: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649) · [dmtx.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_3e7ebe8bdf05fd6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListInit](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)

- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L485)

  **Call shape [`dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L485):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-119)

  Source: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654) · [dmtx.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a6566c49f31763b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListPop](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)

- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L496)

  **Call shape [`dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L496):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-131)

  Source: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655) · [dmtx.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ae9ccc1d5c893b30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListPrint](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)

- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L458)

  **Call shape [`dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L458):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxbytelist.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=en#line-101)

  Source: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653) · [dmtx.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_92b20e13cda773b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxByteListPush](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)

<a id="family-configuration-rays"></a>
### Rays and distances

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `r`, `p0`, `p1` | Ray, or two rays whose intersection is sought. |
| `q`, `point` | Point used for distance measurement, or output point on the ray. |
| `t` | Position parameter along the ray. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1060)

  **Call shape [`dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1060):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-161)

  Source: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620) · [dmtx.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_61cb6c7fffd4bddf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDistanceAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)

- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1066)

  **Call shape [`dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1066):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-146)

  Source: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619) · [dmtx.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9bf6be919f125d2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxDistanceFromRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)

- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L980)

  **Call shape [`dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L980):**

  ```lm2
  image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-200)

  Source: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622) · [dmtx.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_9606d7e6aba6cb83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxPointAlongRay2](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)

- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L994)

  **Call shape [`dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L994):**

  ```lm2
  image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxvector2.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=en#line-180)

  Source: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621) · [dmtx.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_d4a228293a0a310b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRay2Intersect](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)

<a id="family-configuration-regions"></a>
### Code-region search and geometry

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg` | Decoder and detected region. |
| `p00`, `p01`, `p10`, `p11` | Region corners used to update its geometry. |
| `timeout`, `constraint` | Time limit or deterministic search-work limit. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1251)

  Destroy region struct

  **Result:** void

  **Call shape [`dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1251):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-45)

  Source: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_447baded7695bb22).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)

- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L688)

  Find next barcode region

  **Result:** Detected region (if found)

  **Call shape [`dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L688):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-64)

  Source: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_ef01c140b85f1eb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionFindNext](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)

- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L674)

  Find next barcode region

  **Result:** Detected region (if found)

  **Call shape [`dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L674):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-94)

  Source: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_259cd10453e5291b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionFindNextDeterministic](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)

- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L632)

  **Call shape [`dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L632):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-427)

  Source: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588) · [dmtx.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_a703e3047da0d579).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionUpdateCorners](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)

- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L612)

  **Call shape [`dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L612):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxregion.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=en#line-530)

  Source: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590) · [dmtx.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_e00a28cafb3bb6ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxRegionUpdateXfrms](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)

<a id="family-configuration-message"></a>
### Message storage and decoder properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `msg` | Data Matrix message to release or inspect for reader-programming data. The version query takes no arguments. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1093)

  **Call shape [`dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1093):**

  ```lm2
  image\barcode\libdmtx\dmtxHasReaderProgramming()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dmtx.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-95)

  Source: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_42365e4ea50f203a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxHasReaderProgramming](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1239)

  Free memory previously allocated for message

  **Result:** void

  **Call shape [`dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1239):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dmtxmessage.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=en#line-81)

  Source: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_927a26ee470651e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxMessageDestroy](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)

- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1124)

  Use #include to merge the individual .c source files into a single combined file during preprocessing. This allows the project to be organized in files of like-functionality while still keeping a clean namespace. Specifically, internal functions can be static without losing the ability to access them "externally" from the other source files in this list.

  **Call shape [`dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1124):**

  ```lm2
  image\barcode\libdmtx\dmtxVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dmtx.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=en#line-89)

  Source: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#method-capi_55b1ffb777e83f32).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Data Matrix](https://en.wikipedia.org/wiki/Data_Matrix) · [Repository: libdmtx: dmtxVersion](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)

[All operator groups](../operators.en.md)
