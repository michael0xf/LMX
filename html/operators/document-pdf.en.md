# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\pdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L99397) | Create PDF documents, pages, text and vector graphics. |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L100085) | PDF reading and writing with file-owned dictionaries, arrays, objects and streams. |

## Contents

- [Documents, metadata and saving](#purpose-document)
- [Pages and sizes](#purpose-pages)
- [Text and fonts](#purpose-text)
- [Graphics and colors](#purpose-drawing)
- [Images](#purpose-images)
- [Links, annotations and navigation](#purpose-links)

<a id="purpose-document"></a>
## Documents, metadata and saving

A PDF document owns pages, objects and resources. Dictionaries and arrays describe its structure; streams hold bytes. Saving and releasing the document are separate operations.

### Documents, files and objects

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `filename`, `error_cb`, `error_data`, `fp`, `data`, `datalen`, `buffer`, `bufsize` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `version`, `media_box`, `crop_box`, `encryption`, `permissions`, `owner_password`, `user_password` | PDF version, page/crop boxes and encryption settings. Permissions defines permitted actions; passwords belong to document owner and reader. |

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99992)

  Acknowledge an outstanding pdf error

  **Call shape [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99992):**

  ```lm2
  document\pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-574)

  Source: [pdfgen.h:199](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L199) · [pdfgen.h:203](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b1892ab295be00ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_clear_err](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L203)

- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99431)

  Create a new PDF object, with the given page width/height

  **Result:** PDF document object, or NULL on failure

  **Call shape [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99431):**

  ```lm2
  document\pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-686)

  Source: [pdfgen.h:174](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L174) · [pdfgen.h:182](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_500e16312f328667).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_create](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L182)

- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99998)

  Destroy the pdf object, and all of its associated memory

  **Call shape [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99998):**

  ```lm2
  document\pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-763)

  Source: [pdfgen.h:185](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L185) · [pdfgen.h:189](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_3c5cd83b84fc9838).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_destroy](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L189)

- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99445)

  Retrieve the error message if any operation fails

  **Result:** NULL if no error message, string description of error otherwise

  **Call shape [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99445):**

  ```lm2
  document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-563)

  Source: [pdfgen.h:191](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L191) · [pdfgen.h:197](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_fd5d2c46593ba029).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_get_err](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L197)

- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99459)

  Save the given pdf document to the supplied filename.

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99459):**

  ```lm2
  document\pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1130)

  Source: [pdfgen.h:269](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L269) · [pdfgen.h:275](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_eb75225f4319609c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_save](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L275)

- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99511)

  Save the given pdf document to the given FILE output

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99511):**

  ```lm2
  document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1080)

  Source: [pdfgen.h:277](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L277) · [pdfgen.h:283](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0d0fae05dbd2b55f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_save_file](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L283)

- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100837)

  Resource helpers...

  **Call shape [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100837):**

  ```lm2
  document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1606)

  Source: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7079aad292a6be4e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileAddOutputIntent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)

- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102195)

  **Call shape [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102195):**

  ```lm2
  document\pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-113)

  Source: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8c7d83320cc8b4b1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100103)

  **Call shape [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L100103):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-224)

  Source: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187) · [pdfio-file.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9bd08d6935a5b5fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)

- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100987)

  **Call shape [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100987):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-273)

  Source: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188) · [pdfio-file.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_83678cc67e2bdbe3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateArrayObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)

- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100894)

  **Call shape [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100894):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1927)

  Source: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137) · [pdfio-content.c:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1929)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9660ffe5004b27a6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateICCObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)

- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100878)

  **Call shape [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100878):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1981)

  Source: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138) · [pdfio-content.c:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1983)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_732da73ede054eeb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateICCObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)

- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100753)

  **Call shape [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100753):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-301)

  Source: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189) · [pdfio-file.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b0a89d4f8e4e2c25).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateNameObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)

- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100946)

  **Call shape [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100946):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-332)

  Source: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190) · [pdfio-file.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_537d048bcaa53a6a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateNumberObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)

- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L101010)

  **Call shape [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L101010):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-355)

  Source: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191) · [pdfio-file.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2c92acc93ae015b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)

- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100178)

  **Call shape [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100178):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-493)

  Source: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192) · [pdfio-file.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8bccf6e25ad6ec03).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateOutput](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)

- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100200)

  **Call shape [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100200):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-645)

  Source: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196) · [pdfio-file.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dca4b105afdc5e09).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateTemporary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)

- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L101098)

  **Call shape [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L101098):**

  ```lm2
  document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-770)

  Source: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197) · [pdfio-file.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L772)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e47e272a28ab7f2e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileFindObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)

- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L102146)

  **Call shape [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L102146):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-843)

  Source: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a617f56ae03191bc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102223)

  **Call shape [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102223):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-856)

  Source: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_49b3974d4832d03a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetCatalog](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102246)

  **Call shape [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102246):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-867)

  Source: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200) · [pdfio-file.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L868)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dda0ee773c21930c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)

- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L102151)

  **Call shape [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L102151):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-879)

  Source: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0baacf83b9eef2e2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102209)

  **Call shape [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102209):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-890)

  Source: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_81edc6144a9d8934).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetID](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L102156)

  **Call shape [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L102156):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-901)

  Source: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_191cf252350cbe23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L102161)

  **Call shape [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L102161):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-919)

  Source: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a3154217aa0ede6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102251)

  **Call shape [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102251):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-930)

  Source: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205) · [pdfio-file.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a2625f64189c0220).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)

- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102166)

  **Call shape [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102166):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-942)

  Source: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d2d1e65c257cc68b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102232)

  **Call shape [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102232):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-953)

  Source: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207) · [pdfio-file.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L954)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_322089d78a78cf0b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetNumObjs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)

- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L101081)

  **Call shape [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L101081):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-976)

  Source: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209) · [pdfio-file.c:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_32042c636a7f8331).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)

- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101034)

  **Call shape [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L101034):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1009)

  Source: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211) · [pdfio-file.c:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1011)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2cf55b91a7bd2ac7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)

- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102171)

  **Call shape [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102171):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1035)

  Source: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f7dd830c197fdd13).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetProducer](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102176)

  **Call shape [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102176):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1046)

  Source: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bc819fc664b890e8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102181)

  **Call shape [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102181):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1057)

  Source: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5a1d4e5bcf60b5e4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102186)

  **Call shape [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102186):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1068)

  Source: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215) · [pdfio-file.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_091a2bb6edade493).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)

- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100121)

  **Call shape [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L100121):**

  ```lm2
  document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1113)

  Source: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216) · [pdfio-file.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1118)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1c0b0a11ed43c41b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileOpen](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)

- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100785)

  **Call shape [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100785):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

  Source: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217) · [pdfio-file.c:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_03fd6e027cc3f3d9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)

- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101185)

  **Call shape [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101185):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1275)

  Source: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218) · [pdfio-file.c:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1276)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b5e47a2de78ce8d2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)

- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100791)

  **Call shape [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100791):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

  Source: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219) · [pdfio-file.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1289)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f9f77c374fa85ccd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)

- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100797)

  **Call shape [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100797):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1302)

  Source: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220) · [pdfio-file.c:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1303)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_568f9aab629f302c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)

- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100803)

  **Call shape [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100803):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1323)

  Source: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221) · [pdfio-file.c:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f3d58a5d9e760e7e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)

- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101191)

  **Call shape [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101191):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1336)

  Source: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222) · [pdfio-file.c:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1337)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e19fdbc3fba785f3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)

- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100964)

  **Call shape [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100964):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1358)

  Source: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223) · [pdfio-file.c:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1361)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c8fa7890f1fc5060).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)

- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100809)

  **Call shape [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100809):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1393)

  Source: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224) · [pdfio-file.c:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1394)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a83dc8964710e454).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)

- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100815)

  **Call shape [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100815):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

  Source: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225) · [pdfio-file.c:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1407)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e0d9dd90df18127f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)

- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102294)

  **Call shape [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102294):**

  ```lm2
  document\pdf\pdfio\pdfioObjClose(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-19)

  Source: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_34c9ef56968a2b02).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101058)

  **Call shape [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L101058):**

  ```lm2
  document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

  Source: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228) · [pdfio-object.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e7def77c0216898d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)

- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101229)

  **Call shape [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101229):**

  ```lm2
  document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-158)

  Source: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229) · [pdfio-object.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7a06f2cece8653a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjCreateStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)

- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102303)

  **Call shape [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102303):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-252)

  Source: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b1d8f3725e17f6ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102312)

  **Call shape [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102312):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-272)

  Source: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_58d42c4a492e5772).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102341)

  **Call shape [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102341):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-303)

  Source: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0181f98d2d295c21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetGeneration](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102327)

  **Call shape [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102327):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetLength(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-314)

  Source: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b90ea813a21b7f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetLength](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102261)

  **Call shape [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102261):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-359)

  Source: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_53ab49c41b1c5ba9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102332)

  **Call shape [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102332):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-379)

  Source: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6656f1208ec031d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102266)

  **Call shape [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102266):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-403)

  Source: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_347c30898d7522d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetSubtype](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102271)

  **Call shape [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102271):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-433)

  Source: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_407e8f1f96cca2c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101217)

  **Call shape [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101217):**

  ```lm2
  document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-562)

  Source: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238) · [pdfio-object.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c66df76a41024d38).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)

### PDF dictionaries and arrays

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `a`, `pdf` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | A dictionary key or array index, assigned value and its length. During dictionary iteration, a callback receives keys along with cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L102126)

  Functions...

  **Call shape [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L102126):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-25)

  Source: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1b3155b96ef3418e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)

- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100232)

  **Call shape [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100232):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-49)

  Source: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133) · [pdfio-array.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a3a65ca1df58d5a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)

- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100256)

  **Call shape [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100256):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-87)

  Source: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134) · [pdfio-array.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f12ec090c48c204c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)

- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100407)

  **Call shape [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100407):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-111)

  Source: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135) · [pdfio-array.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_49584214d88253d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)

- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100268)

  **Call shape [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100268):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-135)

  Source: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136) · [pdfio-array.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e09a975179ac17a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)

- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100212)

  **Call shape [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100212):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-159)

  Source: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137) · [pdfio-array.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_13175d3256cdc4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)

- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100244)

  **Call shape [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100244):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-183)

  Source: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138) · [pdfio-array.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e52d5a6fcb4db201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)

- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100280)

  **Call shape [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100280):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-207)

  Source: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139) · [pdfio-array.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0659fad67cedef73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)

- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100976)

  **Call shape [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100976):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-256)

  Source: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141) · [pdfio-array.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9b6df76da86683ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)

- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102204)

  **Call shape [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102204):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-301)

  Source: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0a9d87dfcc2ecb2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100292)

  **Call shape [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100292):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

  Source: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143) · [pdfio-array.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ed3b6f95970ba498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)

- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395)

  **Call shape [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-421)

  Source: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144) · [pdfio-array.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d4c001a8b27eb874).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)

- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100331)

  **Call shape [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100331):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

  Source: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145) · [pdfio-array.c:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_855bfcc9408afd67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)

- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100381)

  **Call shape [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100381):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

  Source: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146) · [pdfio-array.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ba3175cdd74c1cd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)

- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100359)

  **Call shape [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100359):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

  Source: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147) · [pdfio-array.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0013afe182a653e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)

- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100303)

  **Call shape [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100303):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

  Source: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148) · [pdfio-array.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b42190da4c35685d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)

- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100320)

  **Call shape [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100320):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

  Source: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149) · [pdfio-array.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_644109ee9227e8f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)

- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100370)

  **Call shape [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100370):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

  Source: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150) · [pdfio-array.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5a377cfc177162a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)

- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100348)

  **Call shape [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100348):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

  Source: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153) · [pdfio-array.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1a762650a2955b6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)

- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100337)

  **Call shape [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100337):**

  ```lm2
  document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

  Source: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154) · [pdfio-array.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L675)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8d8fa98a07dbc8d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayRemove](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)

- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100458)

  **Call shape [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100458):**

  ```lm2
  document\pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

  Source: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156) · [pdfio-dict.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dcea4bff082ebb68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictClear](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)

- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100999)

  **Call shape [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100999):**

  ```lm2
  document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-71)

  Source: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157) · [pdfio-dict.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_28f401304fa125cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)

- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102218)

  **Call shape [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102218):**

  ```lm2
  document\pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-157)

  Source: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e5966116ce8840a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100492)

  **Call shape [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100492):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

  Source: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159) · [pdfio-dict.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5311a9a5e732262c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)

- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100696)

  **Call shape [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100696):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

  Source: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160) · [pdfio-dict.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ff0235f42d6affb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)

- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100464)

  **Call shape [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100464):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

  Source: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161) · [pdfio-dict.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9e68e57ff023da41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)

- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100514)

  **Call shape [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100514):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

  Source: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162) · [pdfio-dict.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a413c6aa81077318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)

- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100419)

  **Call shape [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100419):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

  Source: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163) · [pdfio-dict.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2e2523a00a02bf11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)

- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100735)

  **Call shape [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100735):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

  Source: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164) · [pdfio-dict.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7f28308c4830d8da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetKey](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)

- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100430)

  **Call shape [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100430):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

  Source: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165) · [pdfio-dict.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_33a23cff58521e3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)

- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L102136)

  **Call shape [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L102136):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-427)

  Source: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a874837a6573db7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetNumPairs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100447)

  **Call shape [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100447):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

  Source: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167) · [pdfio-dict.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e689e203ad953e3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)

- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100503)

  **Call shape [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100503):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

  Source: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168) · [pdfio-dict.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8d1da5fc2af4030c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)

- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100481)

  **Call shape [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100481):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

  Source: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171) · [pdfio-dict.c:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9495b9dd0e11908c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)

- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100723)

  **Call shape [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100723):**

  ```lm2
  document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-651)

  Source: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172) · [pdfio-dict.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a4de7bb3787b64e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictIterateKeys](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)

- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100593)

  **Call shape [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100593):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

  Source: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173) · [pdfio-dict.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L744)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_de0f585b6029b62d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)

- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100551)

  **Call shape [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100551):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-769)

  Source: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174) · [pdfio-dict.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_abd578f3f8cadc6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)

- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100579)

  **Call shape [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100579):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

  Source: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175) · [pdfio-dict.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_75c769e441c49f6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)

- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100710)

  **Call shape [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100710):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

  Source: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176) · [pdfio-dict.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e794d9a2ffe9cea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)

- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100621)

  **Call shape [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100621):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

  Source: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177) · [pdfio-dict.c:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dc5e5c51091c2976).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)

- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100528)

  **Call shape [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100528):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

  Source: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178) · [pdfio-dict.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d6c7b222bb8f3fab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)

- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100470)

  **Call shape [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100470):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

  Source: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179) · [pdfio-dict.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L902)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_33fedf66778837c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetNull](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)

- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100565)

  **Call shape [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100565):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

  Source: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180) · [pdfio-dict.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L924)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a592f32ef6534d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)

- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100635)

  **Call shape [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100635):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

  Source: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181) · [pdfio-dict.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_cebb6605eb8c13ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)

### Content streams

| Arguments | Meaning and use |
| --- | --- |
| `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Read/write bytes and length, or an output string/format. The stream retains its position between successive calls. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102410)

  **Call shape [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102410):**

  ```lm2
  document\pdf\pdfio\pdfioStreamClose(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-28)

  Source: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b25329a67df41f71).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101862)

  **Call shape [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101862):**

  ```lm2
  document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-347)

  Source: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245) · [pdfio-stream.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_73b1d76620870f54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamConsume](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)

- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101850)

  **Call shape [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101850):**

  ```lm2
  document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-395)

  Source: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246) · [pdfio-stream.c:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a2721e1c2d10c5d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamGetToken](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)

- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101829)

  **Call shape [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101829):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-661)

  Source: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247) · [pdfio-stream.c:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f1b50d6a0e77034a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPeek](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)

- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Call form `pdfioStreamPrintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-712)

  Source: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248) · [pdfio-stream.c:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPrintf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)

- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101272)

  **Call shape [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101272):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-760)

  Source: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250) · [pdfio-stream.c:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_be635a34b8fe5100).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPuts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)

- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101836)

  **Call shape [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101836):**

  ```lm2
  document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-780)

  Source: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251) · [pdfio-stream.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_37f9b05a7022d43a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamRead](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)

- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101335)

  **Call shape [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101335):**

  ```lm2
  document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-846)

  Source: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252) · [pdfio-stream.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L848)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b62dbe94266a35d7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamWrite](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)

### Geometry and content state

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99654)

  Add a cubic bezier curve to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99654):**

  ```lm2
  document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1805)

  Source: [pdfgen.h:335](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L335) · [pdfgen.h:351](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_1a17667a1f85af20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_cubic_bezier](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L351)

- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99708)

  Add an ellipse to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99708):**

  ```lm2
  document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1899)

  Source: [pdfgen.h:391](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L391) · [pdfgen.h:404](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_f413221b3703a0f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_ellipse](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L404)

- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99602)

  Add an outline polygon to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99602):**

  ```lm2
  document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1992)

  Source: [pdfgen.h:456](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L456) · [pdfgen.h:467](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_989a3135dd634eb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_polygon](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L467)

- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99738)

  Add a quadratic bezier curve to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99738):**

  ```lm2
  document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1827)

  Source: [pdfgen.h:356](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L356) · [pdfgen.h:370](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_7c342e1cfffe64f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_quadratic_bezier](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L370)

- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101321)

  PDF content drawing functions...

  **Call shape [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101321):**

  ```lm2
  document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-484)

  Source: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe05d65dab9bdebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentBeginMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)

- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102360)

  **Call shape [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102360):**

  ```lm2
  document\pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-567)

  Source: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75) · [pdfio-content.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2931cb3a9b38fa9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentEndMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)

- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101797)

  **Call shape [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101797):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-606)

  Source: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78) · [pdfio-content.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e76f9d4d5575d852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixConcat](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)

- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101473)

  **Call shape [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101473):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-638)

  Source: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80) · [pdfio-content.c:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a35cc59cd2011c96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixScale](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)

- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101486)

  **Call shape [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101486):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-652)

  Source: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81) · [pdfio-content.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f3e2895601f52d91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixTranslate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)

- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102375)

  **Call shape [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102375):**

  ```lm2
  document\pdf\pdfio\pdfioContentRestore(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-785)

  Source: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90) · [pdfio-content.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L786)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b98461d5b6852b6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentRestore](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)

- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102380)

  **Call shape [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102380):**

  ```lm2
  document\pdf\pdfio\pdfioContentSave(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-797)

  Source: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_4f83d7353c43eb0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSave](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101358)

  **Call shape [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101358):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-916)

  Source: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99) · [pdfio-content.c:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_717bc506cd33f850).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFlatness](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)

- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101409)

  **Call shape [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101409):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-968)

  Source: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103) · [pdfio-content.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L970)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6dbd35187854ac98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetMiterLimit](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)

### Fonts and supporting data

| Arguments | Meaning and use |
| --- | --- |
| `font` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `font`, `s`, `size` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100138)

  Functions...

  **Call shape [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L100138):**

  ```lm2
  document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-342)

  Source: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7cc0b7c7aa248637).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)

- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100156)

  **Call shape [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100156):**

  ```lm2
  document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

  Source: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84) · [ttf.c:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ca483cd1b5c50341).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfCreateData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)

- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102531)

  **Call shape [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102531):**

  ```lm2
  document\pdf\pdfio\ttfDelete(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-415)

  Source: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ebe7fc22008a296f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfDelete](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102453)

  **Call shape [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102453):**

  ```lm2
  document\pdf\pdfio\ttfGetAscent(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-452)

  Source: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_507901e4d377d1b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetAscent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101914)

  **Call shape [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101914):**

  ```lm2
  document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-467)

  Source: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87) · [ttf.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3a08f36611769fa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetBounds](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)

- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101902)

  **Call shape [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101902):**

  ```lm2
  document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

  Source: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88) · [ttf.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_76b2cc8cc8b4439f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetCMap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)

- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102420)

  **Call shape [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102420):**

  ```lm2
  document\pdf\pdfio\ttfGetCopyright(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-526)

  Source: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_913a7cbf7661a70c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetCopyright](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102463)

  **Call shape [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102463):**

  ```lm2
  document\pdf\pdfio\ttfGetDescent(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-537)

  Source: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ea56518d38e0bb4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetDescent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101878)

  **Call shape [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101878):**

  ```lm2
  document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-554)

  Source: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92) · [ttf.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_486997861e5fab56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetExtents](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)

- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102425)

  **Call shape [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102425):**

  ```lm2
  document\pdf\pdfio\ttfGetFamily(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-650)

  Source: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_757474180b249c6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetFamily](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102444)

  **Call shape [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102444):**

  ```lm2
  document\pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-661)

  Source: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_67c414ed3a794da3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetItalicAngle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102430)

  **Call shape [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102430):**

  ```lm2
  document\pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-705)

  Source: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98) · [ttf.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0fc0d18ddc682644).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetPostScriptName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)

- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102505)

  **Call shape [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102505):**

  ```lm2
  document\pdf\pdfio\ttfGetStretch(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-717)

  Source: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5e93d65b5c61f2d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetStretch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102514)

  **Call shape [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102514):**

  ```lm2
  document\pdf\pdfio\ttfGetStyle(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-728)

  Source: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_59d3d98e69266d4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetStyle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102435)

  **Call shape [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102435):**

  ```lm2
  document\pdf\pdfio\ttfGetVersion(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-739)

  Source: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe09e61d9d12d481).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102523)

  **Call shape [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102523):**

  ```lm2
  document\pdf\pdfio\ttfGetWeight(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-750)

  Source: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_58213007a1871420).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetWeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102487)

  **Call shape [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102487):**

  ```lm2
  document\pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-796)

  Source: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_977f09f213b685a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfIsFixedPitch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Page number/source page, parameter dictionary and rotation angle. Decode selects decoding of an opened page stream; ch is used for character width. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99983)

  Add a new page to the given pdf

  **Result:** new page object

  **Call shape [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99983):**

  ```lm2
  document\pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-816)

  Source: [pdfgen.h:251](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L251) · [pdfgen.h:256](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_268c763fd31be329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_append_page](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L256)

- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99964)

  Retrieves a PDF document height

  **Result:** height of PDF document (in points)

  **Call shape [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99964):**

  ```lm2
  document\pdf\pdfgen\pdf_height(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-758)

  Source: [pdfgen.h:237](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L237) · [pdfgen.h:242](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0664010e65fe2217).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_height](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L242)

- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99620)

  Adjust the width/height of a specific page

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99620):**

  ```lm2
  document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-831)

  Source: [pdfgen.h:258](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L258) · [pdfgen.h:266](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_6c560ee1679af1ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_page_set_size](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L266)

- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99971)

  Retrieves a PDF document width

  **Result:** width of PDF document (in points)

  **Call shape [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99971):**

  ```lm2
  document\pdf\pdfgen\pdf_width(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-753)

  Source: [pdfgen.h:244](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L244) · [pdfgen.h:249](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_69504dbf1022ce9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_width](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L249)

- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L102114)

  **Call shape [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L102114):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-545)

  Source: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_98004f45defe6c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetSize](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101347)

  **Call shape [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101347):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-619)

  Source: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79) · [pdfio-content.c:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2403ecd85f2ab93d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixRotate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)

- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101022)

  TODO: Add number, array, string, etc. versions of pdfioFileCreateObject?

  **Call shape [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L101022):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-513)

  Source: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_74341e051cc26654).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreatePage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)

- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102237)

  **Call shape [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102237):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-965)

  Source: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0f84f2a6e707f7fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetNumPages](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L101087)

  **Call shape [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L101087):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-991)

  Source: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210) · [pdfio-file.c:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L992)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2ab1f53e766b754d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetPage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)

- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101069)

  **Call shape [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L101069):**

  ```lm2
  document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

  Source: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240) · [pdfio-page.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3083fee127addc05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)

- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102350)

  **Call shape [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102350):**

  ```lm2
  document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-141)

  Source: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241) · [pdfio-page.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1e072020267469b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageGetNumStreams](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)

- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101243)

  **Call shape [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101243):**

  ```lm2
  document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-162)

  Source: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242) · [pdfio-page.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_efb75499db865525).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)

- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102458)

  **Call shape [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102458):**

  ```lm2
  document\pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-493)

  Source: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_758866442027eea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetCapHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101890)

  **Call shape [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101890):**

  ```lm2
  document\pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-761)

  Source: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102) · [ttf.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L762)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_50a773a03e338300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)

- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102478)

  **Call shape [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102478):**

  ```lm2
  document\pdf\pdfio\ttfGetXHeight(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-785)

  Source: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_46f241ec40a24c41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetXHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

<a id="example-capi_69504dbf1022ce9e"></a>
### Call template: `document\pdf\pdf_width`

Read the configured width of an unsaved 300-by-200-point document.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\pdf\pdfgen\const_struct_pdf_doc: pdf
        return: float
        run:
            return: document\pdf\pdf_width(pdf)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pdf` | A live pdf_doc successfully created with width 300.0 and height 200.0 points; no output file is opened. |

Conditions of this example:

- Keep the document alive through the query and release it with pdf_destroy afterward.

The check expects the native result: `300.0`.

[LMX example](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="example-capi_98004f45defe6c26"></a>
### Call template: `document\pdf\pdfioArrayGetSize`

Count two numeric values in a PDF array.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\pdf\pdfio\pdfio_array_t: a
        return: size_t
        run:
            return: document\pdf\pdfioArrayGetSize(a)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | A pdfio_array_t created in a live fixture-owned pdfio_file_t, with two successful pdfioArrayAppendNumber operations for 1 and 2. |

Conditions of this example:

- Use an isolated in-memory or disposable output fixture and verify both append operations before calling the accessor.
- The array belongs to its PDFio file; keep that file open through the call and release the file through PDFio after the test.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L61)

Test execution status: `NOT_RUN`.

<a id="purpose-text"></a>
## Text and fonts

Select a font, size and placement settings before writing text. Width measurement supports alignment and wrapping; the selected text interface determines string encoding.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99565)

  Add a text string to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99565):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1338)

  Source: [pdfgen.h:285](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L285) · [pdfgen.h:296](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_030ad8ee2780a076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_text](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L296)

- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99541)

  Add a text string to the document, making it wrap if it is too long

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99541):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1675)

  Source: [pdfgen.h:300](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L300) · [pdfgen.h:315](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_8fc3a9675c1fc27c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_text_wrap](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L315)

- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99497)

  Calculate the width of a given string in the current font

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99497):**

  ```lm2
  document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1654)

  Source: [pdfgen.h:220](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L220) · [pdfgen.h:234](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_c6041e80ea268b49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_get_font_text_width](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L234)

- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99475)

  Sets the font to use for text objects. Default value is Times-Roman if this function is not called. Note: The font selection should be done before text is output, and will remain until pdf_set_font is called again.

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99475):**

  ```lm2
  document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-789)

  Source: [pdfgen.h:205](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L205) · [pdfgen.h:218](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_5281e01e5fb4f699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_set_font](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L218)

- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100218)

  **Call shape [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100218):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-232)

  Source: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140) · [pdfio-array.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d88155222432ef01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)

- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100309)

  **Call shape [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100309):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

  Source: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152) · [pdfio-array.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ad8f8df992374a2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)

- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101442)

  **Call shape [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101442):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1066)

  Source: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110) · [pdfio-content.c:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6401884f7c91839b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextCharacterSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)

- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101286)

  **Call shape [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101286):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1079)

  Source: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111) · [pdfio-content.c:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1081)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_03b7d4f811c0fc36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)

- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101398)

  **Call shape [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101398):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1093)

  Source: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112) · [pdfio-content.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_29f7c0baad9d8d47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextLeading](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)

- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101803)

  **Call shape [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101803):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1106)

  Source: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113) · [pdfio-content.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1108)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_4da7e77588c4850a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)

- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101815)

  **Call shape [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101815):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1119)

  Source: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114) · [pdfio-content.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3f51cac8b6bee61d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextRenderingMode](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)

- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101431)

  **Call shape [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101431):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1132)

  Source: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115) · [pdfio-content.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_50dd6ba19cf64f1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextRise](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)

- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101448)

  **Call shape [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101448):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1145)

  Source: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116) · [pdfio-content.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_27099eb5337c6964).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextWordSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)

- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101420)

  **Call shape [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101420):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1158)

  Source: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117) · [pdfio-content.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2ba44347923507e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextXScaling](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)

- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102390)

  **Call shape [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102390):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1182)

  Source: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119) · [pdfio-content.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1183)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bd3e56e483ff65c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextBegin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)

- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102395)

  **Call shape [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102395):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1194)

  Source: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_08756c8eda5dfd77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101205)

  **Call shape [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101205):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1211)

  Source: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121) · [pdfio-content.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7c49212f4010fba2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextMeasure](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)

- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101493)

  **Call shape [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101493):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1339)

  Source: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122) · [pdfio-content.c:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1340)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a9729c147729077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextMoveLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)

- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101500)

  **Call shape [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101500):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1353)

  Source: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123) · [pdfio-content.c:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_103b6013ebcf958c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)

- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102400)

  **Call shape [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102400):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1369)

  Source: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124) · [pdfio-content.c:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1370)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_24b7490dcaf81833).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNewLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)

- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101693)

  **Call shape [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101693):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1402)

  Source: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125) · [pdfio-content.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1405)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_239f77af6a6b69bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNewLineShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)

- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Call form `pdfioContentTextNewLineShowf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1452)

  Source: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126) · [pdfio-content.c:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1455)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNewLineShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)

- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102405)

  **Call shape [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102405):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1383)

  Source: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127) · [pdfio-content.c:1384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1384)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_75cd13b37193d279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNextLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)

- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101743)

  **Call shape [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101743):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1483)

  Source: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128) · [pdfio-content.c:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1486)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_56b6686b30dd04be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)

- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101761)

  **Call shape [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101761):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1549)

  Source: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130) · [pdfio-content.c:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1554)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_55c177b6b7717180).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextShowJustified](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)

- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Call form `pdfioContentTextShowf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1512)

  Source: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129) · [pdfio-content.c:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1515)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)

- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100436)

  **Call shape [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100436):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

  Source: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170) · [pdfio-dict.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_450b4d135b979dfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)

- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100535)

  **Call shape [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100535):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

  Source: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183) · [pdfio-dict.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1002)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0ca0e8a64b666478).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)

- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Call form `pdfioDictSetStringf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1026)

  Source: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184) · [pdfio-dict.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1027)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetStringf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)

- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100747)

  **Call shape [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100747):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1708)

  Source: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134) · [pdfio-content.c:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1710)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8970ad8773ffa630).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateFontObjFromBase](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)

- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100934)

  **Call shape [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100934):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1768)

  Source: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135) · [pdfio-content.c:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1770)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_62d9dbc86026d62f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateFontObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)

- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100864)

  **Call shape [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100864):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1843)

  Source: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136) · [pdfio-content.c:1845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1845)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_541b7818418f4d20).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateFontObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)

- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100775)

  **Call shape [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100775):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-592)

  Source: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195) · [pdfio-file.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_abf103b33629f376).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateStringObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)

- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100648)

  **Call shape [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100648):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2379)

  Source: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149) · [pdfio-content.c:2380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2380)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_594e29f8a624b1d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageDictAddFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)

- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101705)

  **Call shape [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101705):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-740)

  Source: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249) · [pdfio-stream.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L741)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9577cb75de8d6e2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPutChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)

- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100764)

  **Call shape [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100764):**

  ```lm2
  document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-717)

  Source: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254) · [pdfio-string.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8f39231666704616).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStringCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)

- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Call form `pdfioStringCreatef`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-793)

  Source: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255) · [pdfio-string.c:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L795)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStringCreatef](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)

- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102468)

  **Call shape [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102468):**

  ```lm2
  document\pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-672)

  Source: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c1df1181096df88e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetMaxChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102473)

  **Call shape [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102473):**

  ```lm2
  document\pdf\pdfio\ttfGetMinChar(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-683)

  Source: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_80748c972ef52cd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetMinChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102496)

  **Call shape [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102496):**

  ```lm2
  document\pdf\pdfio\ttfGetNumFonts(input_font)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ttf.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-694)

  Source: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2dc6f4ffcce21db2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetNumFonts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | RGB/CMYK components, color-space settings or an array of drawing commands with its operation count. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99928)

  Add a barcode to the document

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99928):**

  ```lm2
  document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2237)

  Source: [pdfgen.h:507](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L507) · [pdfgen.h:520](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_2c32cb1db1b808a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_barcode](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L520)

- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99881)

  Add a circle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99881):**

  ```lm2
  document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1948)

  Source: [pdfgen.h:408](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L408) · [pdfgen.h:420](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b30090617c8d9753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_circle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L420)

- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99952)

  Add a custom path to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99952):**

  ```lm2
  document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1840)

  Source: [pdfgen.h:375](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L375) · [pdfgen.h:386](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_ca42ffc3b9d6c9a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_custom_path](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L386)

- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99589)

  Add a filled polygon to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99589):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2013)

  Source: [pdfgen.h:471](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L471) · [pdfgen.h:482](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_75e90b0934ed70ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_filled_polygon](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L482)

- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99841)

  Add a filled rectangle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99841):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1974)

  Source: [pdfgen.h:440](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L440) · [pdfgen.h:452](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b2271a8e19431571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_filled_rectangle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L452)

- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99816)

  Add a line to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99816):**

  ```lm2
  document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1786)

  Source: [pdfgen.h:320](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L320) · [pdfgen.h:332](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_02378b6a48c3d7be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_line](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L332)

- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99855)

  Add an outline rectangle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99855):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1956)

  Source: [pdfgen.h:424](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L424) · [pdfgen.h:436](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0fc9f8b49fc9e63b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_rectangle](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L436)

- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99766)

  Add a raw 24 bit per pixel RGB buffer as an image to the document

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99766):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2502)

  Source: [pdfgen.h:541](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L541) · [pdfgen.h:554](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_61b9e555f702f33d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_rgb24](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L554)

- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101047)

  Functions...

  **Call shape [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L101047):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-200)

  Source: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6a19a7e1fd01e939).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromICCObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)

- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L101130)

  **Call shape [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L101130):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-227)

  Source: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66) · [pdfio-content.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0cc06e5fcf141931).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)

- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L101112)

  **Call shape [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L101112):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-313)

  Source: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67) · [pdfio-content.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d8c292ef14facb46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromPalette](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)

- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L101160)

  **Call shape [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L101160):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-343)

  Source: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68) · [pdfio-content.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c0d0ef9dd3498f50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromPrimaries](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)

- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101174)

  **Call shape [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101174):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-419)

  Source: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69) · [pdfio-content.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b18764a8e7aae02e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromStandard](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)

- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101717)

  **Call shape [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101717):**

  ```lm2
  document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-529)

  Source: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73) · [pdfio-content.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_736ccbbdc5748892).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentClip](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)

- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101723)

  **Call shape [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101723):**

  ```lm2
  document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-579)

  Source: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76) · [pdfio-content.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_62290b2cd4956539).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentFill](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)

- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101729)

  **Call shape [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101729):**

  ```lm2
  document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-592)

  Source: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77) · [pdfio-content.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8a825eddf831991a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentFillAndStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)

- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102365)

  **Call shape [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102365):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-666)

  Source: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82) · [pdfio-content.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2b074edc7cba1d7b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)

- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101675)

  **Call shape [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101675):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-678)

  Source: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83) · [pdfio-content.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L679)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2400790a543ab6c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathCurve](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)

- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101619)

  **Call shape [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101619):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-696)

  Source: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84) · [pdfio-content.c:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_05c139fa17f813f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathCurve13](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)

- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101636)

  **Call shape [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101636):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-712)

  Source: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85) · [pdfio-content.c:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L713)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_59db04057fa6c94d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathCurve23](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)

- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102370)

  **Call shape [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102370):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-730)

  Source: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_142547a1f5f81c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101513)

  **Call shape [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101513):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-741)

  Source: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87) · [pdfio-content.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L742)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6dc1da7d167950b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathLineTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)

- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101520)

  **Call shape [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101520):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-755)

  Source: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88) · [pdfio-content.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7151ed5598ab2762).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)

- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101653)

  **Call shape [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101653):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-769)

  Source: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89) · [pdfio-content.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L774)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_21145a614bd24101).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)

- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101536)

  **Call shape [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101536):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-811)

  Source: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92) · [pdfio-content.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_69971e4747beb8d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetDashPattern](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)

- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101593)

  **Call shape [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101593):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-831)

  Source: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93) · [pdfio-content.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L833)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f23cadd76c510abc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)

- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101369)

  **Call shape [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101369):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-847)

  Source: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94) · [pdfio-content.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L849)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5c45572c435e16bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)

- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101551)

  **Call shape [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101551):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-860)

  Source: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95) · [pdfio-content.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0941b04df0008f97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)

- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101375)

  **Call shape [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101375):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-875)

  Source: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96) · [pdfio-content.c:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3617514c1a1f72d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)

- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101559)

  **Call shape [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101559):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-888)

  Source: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97) · [pdfio-content.c:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6fa5184ba3e03fa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)

- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101255)

  **Call shape [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101255):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-903)

  Source: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98) · [pdfio-content.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_14e2a08904d3f6f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)

- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101773)

  **Call shape [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101773):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-929)

  Source: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100) · [pdfio-content.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a1aa5ddfe4ff2e85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetLineCap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)

- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101785)

  **Call shape [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101785):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-942)

  Source: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101) · [pdfio-content.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_71e76462834d4d55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetLineJoin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)

- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101459)

  **Call shape [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101459):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-955)

  Source: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102) · [pdfio-content.c:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L956)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_eb2a06a86ad24845).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetLineWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)

- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101602)

  **Call shape [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101602):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-981)

  Source: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104) · [pdfio-content.c:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_326b2d5f095e7a9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)

- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101381)

  **Call shape [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101381):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-997)

  Source: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105) · [pdfio-content.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L999)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8edeff5831e9d58b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)

- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101567)

  **Call shape [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101567):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1010)

  Source: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106) · [pdfio-content.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1014)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_453b81892e90f9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)

- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101387)

  **Call shape [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101387):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1025)

  Source: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107) · [pdfio-content.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1027)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8e84516cba91447b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)

- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101575)

  **Call shape [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101575):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1038)

  Source: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108) · [pdfio-content.c:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1042)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c4ab5b17c9b3613d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)

- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101261)

  **Call shape [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101261):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1053)

  Source: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109) · [pdfio-content.c:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1055)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe6fac3cc55937cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)

- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102385)

  **Call shape [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102385):**

  ```lm2
  document\pdf\pdfio\pdfioContentStroke(input_st)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1171)

  Source: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_67d88a5d3f4d66eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100669)

  **Call shape [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100669):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

  Source: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169) · [pdfio-dict.c:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_01ea15476b91ddce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)

- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100682)

  **Call shape [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100682):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

  Source: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182) · [pdfio-dict.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6091de99c0c3604e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)

- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100607)

  Page dictionary helpers...

  **Call shape [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100607):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2333)

  Source: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0636184d04090281).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageDictAddColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Source pixels with dimensions/channel count or an image file. Alpha describes transparency; interpolate selects interpolation when scaling. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99680)

  Add image data as an image to the document. Image data must be one of: JPEG, PNG, PPM or BMP formats

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99680):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2803)

  Source: [pdfgen.h:524](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L524) · [pdfgen.h:537](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_36152f0243ee3de4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_image_data](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L537)

- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99790)

  Add an image file as an image to the document. Support image formats: JPEG, PNG, BMP & PPM

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99790):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2829)

  Source: [pdfgen.h:558](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L558) · [pdfgen.h:570](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_6f284dd1c94adb4f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_image_file](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L570)

- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101306)

  **Call shape [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101306):**

  ```lm2
  document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-545)

  Source: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74) · [pdfio-content.c:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f804db2d77f5232a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentDrawImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)

- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100918)

  **Call shape [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100918):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2076)

  Source: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139) · [pdfio-content.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2083)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bcd8ecace4475d34).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateImageObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)

- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100851)

  **Call shape [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100851):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2141)

  Source: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140) · [pdfio-content.c:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2143)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a680ea7c40fe031f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateImageObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)

- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102322)

  Image object helpers...

  **Call shape [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102322):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2221)

  Source: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_663a1ea8da87e7af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioImageGetBytesPerLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)

- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102280)

  **Call shape [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102280):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2293)

  Source: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e08c9a4261551b90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioImageGetHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102285)

  **Call shape [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102285):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2307)

  Source: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a8bfb63f2398818a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioImageGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100655)

  **Call shape [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100655):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2422)

  Source: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150) · [pdfio-content.c:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2423)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a7de139d690938e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageDictAddImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `parent`, `name`, `page` | Parent bookmark, caption and target page. Parent determines the new entry’s place in the navigation tree. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99900)

  Add a bookmark to the document

  **Result:** < 0 on failure, new bookmark id on success

  **Call shape [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99900):**

  ```lm2
  document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1179)

  Source: [pdfgen.h:486](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L486) · [pdfgen.h:496](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_03b8acb9845478f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfgen: pdf_add_bookmark](https://github.com/AndreRenaud/PDFGen/blob/e75438983ab0fb66f51b2cfb71b78d038b680045/pdfgen.h#L496)

[All operator groups](../operators.en.md)
