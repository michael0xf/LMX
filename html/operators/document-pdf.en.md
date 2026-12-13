# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\pdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_pdfgen.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L99302) | Create PDF documents, pages, text and vector graphics. |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L99935) | PDF reading and writing with file-owned dictionaries, arrays, objects and streams. |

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

- [`document\pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99824)

  Acknowledge an outstanding pdf error

  **Call shape [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L99824):**

  ```lm2
  document\pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  **C implementation:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-574)

  Source: [pdfgen.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-199) · [LMX adapter: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99819) · [pdfgen.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-203) · [LMX adapter: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99819)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b1892ab295be00ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:203 (pdfgen: pdf_clear_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-203) · [LMX adapter: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99819)

- [`document\pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99315)

  Create a new PDF object, with the given page width/height

  **Result:** PDF document object, or NULL on failure

  **Call shape [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L99315):**

  ```lm2
  document\pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  **C implementation:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-686)

  Source: [pdfgen.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-174) · [LMX adapter: document.lm2:99305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99305) · [pdfgen.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-182) · [LMX adapter: document.lm2:99305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99305)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_500e16312f328667).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:182 (pdfgen: pdf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-182) · [LMX adapter: document.lm2:99305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99305)

  <a id="scenario-more_data_pdfgen_page"></a>
  **Build a PDF page containing text**

  Create a page measuring 200 by 100 points and place Hello in Courier. A PDF point is 1/72 inch; measure the text with the same font.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_pdfgen.lm2"

  PdfgenPage:
      return: int
      run:
          @document\pdf\pdfgen\struct_pdf_doc: pdfDocument := document\pdf\pdf_create(200, 100, 0)
          float: width
          [5]char: signature
          @Standard\File: file := Standard\tmpfile()
          Standard\assert(pdfDocument != 0 && file != 0)
          Standard\assert(document\pdf\pdf_set_font(pdfDocument, "Courier") = 0)
          @document\pdf\pdfgen\struct_pdf_object: page := document\pdf\pdf_append_page(pdfDocument)
          Standard\assert(page != 0)
          Standard\assert(document\pdf\pdf_add_text(pdfDocument, page, "Hello", 10, 20, 50, PdfgenNative\PDF_BLACK()) = 0)
          Standard\assert(document\pdf\pdf_get_font_text_width(pdfDocument, "Courier", "Hello", 10, @width) = 0 && width > 29.95 && width < 29.97)
          Standard\assert(document\pdf\pdf_save_file(pdfDocument, file) = 0)
          Standard\rewind(file)
          Standard\assert(Standard\fread(@signature[0], 1, 5, file) = 5 && Standard\memcmp(@signature[0], "%PDF-", 5) = 0)
          Standard\assert(Standard\fclose(file) = 0)
          document\pdf\pdf_destroy(pdfDocument)
          Standard\puts("PDF page: 200 x 100; text width: 29.96")
          return: 0
  ```

  At font size 10, the computed width of Hello is about 29.96 points. The saved stream starts with %PDF-; close the file and release the document after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.lm3&lang=en&ref=main#line-1)

- [`document\pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99830)

  Destroy the pdf object, and all of its associated memory

  **Call shape [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L99830):**

  ```lm2
  document\pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  **C implementation:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-763)

  Source: [pdfgen.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-185) · [LMX adapter: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99819) · [pdfgen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-189) · [LMX adapter: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99819)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_3c5cd83b84fc9838).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:189 (pdfgen: pdf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-189) · [LMX adapter: document.lm2:99819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99819)

- [`document\pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99329)

  Retrieve the error message if any operation fails

  **Result:** NULL if no error message, string description of error otherwise

  **Call shape [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L99329):**

  ```lm2
  document\pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  **C implementation:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-563)

  Source: [pdfgen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-191) · [LMX adapter: document.lm2:99320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99320) · [pdfgen.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-197) · [LMX adapter: document.lm2:99320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99320)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_fd5d2c46593ba029).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:197 (pdfgen: pdf_get_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-197) · [LMX adapter: document.lm2:99320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99320)

- [`document\pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99343)

  Save the given pdf document to the supplied filename.

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L99343):**

  ```lm2
  document\pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  **C implementation:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1130)

  Source: [pdfgen.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-269) · [LMX adapter: document.lm2:99334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99334) · [pdfgen.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-275) · [LMX adapter: document.lm2:99334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99334)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_eb75225f4319609c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:275 (pdfgen: pdf_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-275) · [LMX adapter: document.lm2:99334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99334)

- [`document\pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99394)

  Save the given pdf document to the given FILE output

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L99394):**

  ```lm2
  document\pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  **C implementation:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1080)

  Source: [pdfgen.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-277) · [LMX adapter: document.lm2:99385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99385) · [pdfgen.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-283) · [LMX adapter: document.lm2:99385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99385)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0d0fae05dbd2b55f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:283 (pdfgen: pdf_save_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-283) · [LMX adapter: document.lm2:99385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99385)

- [`document\pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100677)

  Resource helpers...

  **Call shape [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L100677):**

  ```lm2
  document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  **C implementation:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1606)

  Source: [pdfio-content.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-132) · [LMX adapter: document.lm2:100664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100664) · [pdfio-content.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-133) · [LMX adapter: document.lm2:100664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100664)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7079aad292a6be4e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:133 (pdfio: pdfioFileAddOutputIntent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-133) · [LMX adapter: document.lm2:100664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100664)

- [`document\pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102031)

  **Call shape [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L102031):**

  ```lm2
  document\pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-113)

  Source: [pdfio.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-186) · [LMX adapter: document.lm2:102026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102026)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8c7d83320cc8b4b1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:186 (pdfio: pdfioFileClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-186) · [LMX adapter: document.lm2:102026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102026)

- [`document\pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L99951)

  **Call shape [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L99951):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-224)

  Source: [pdfio.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-187) · [LMX adapter: document.lm2:99938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99938) · [pdfio-file.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-228)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9bd08d6935a5b5fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:187 (pdfio: pdfioFileCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-187) · [LMX adapter: document.lm2:99938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99938)

- [`document\pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100822)

  **Call shape [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L100822):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  **C implementation:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-273)

  Source: [pdfio.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-188) · [LMX adapter: document.lm2:100815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100815) · [pdfio-file.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-275)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_83678cc67e2bdbe3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:188 (pdfio: pdfioFileCreateArrayObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-188) · [LMX adapter: document.lm2:100815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100815)

- [`document\pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100733)

  **Call shape [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100733):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  **C implementation:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1927)

  Source: [pdfio-content.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-137) · [LMX adapter: document.lm2:100723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100723) · [pdfio-content.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1929)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9660ffe5004b27a6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:137 (pdfio: pdfioFileCreateICCObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-137) · [LMX adapter: document.lm2:100723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100723)

- [`document\pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100718)

  **Call shape [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100718):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  **C implementation:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1981)

  Source: [pdfio-content.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-138) · [LMX adapter: document.lm2:100709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100709) · [pdfio-content.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1983)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_732da73ede054eeb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:138 (pdfio: pdfioFileCreateICCObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-138) · [LMX adapter: document.lm2:100709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100709)

- [`document\pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100597)

  **Call shape [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L100597):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  **C implementation:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-301)

  Source: [pdfio.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-189) · [LMX adapter: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100584) · [pdfio-file.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-303)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b0a89d4f8e4e2c25).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:189 (pdfio: pdfioFileCreateNameObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-189) · [LMX adapter: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100584)

- [`document\pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100782)

  **Call shape [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L100782):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  **C implementation:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-332)

  Source: [pdfio.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-190) · [LMX adapter: document.lm2:100775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100775) · [pdfio-file.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_537d048bcaa53a6a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:190 (pdfio: pdfioFileCreateNumberObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-190) · [LMX adapter: document.lm2:100775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100775)

- [`document\pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L100845)

  **Call shape [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L100845):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  **C implementation:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-355)

  Source: [pdfio.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-191) · [LMX adapter: document.lm2:100838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100838) · [pdfio-file.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2c92acc93ae015b4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:191 (pdfio: pdfioFileCreateObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-191) · [LMX adapter: document.lm2:100838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100838)

- [`document\pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100024)

  **Call shape [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L100024):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-493)

  Source: [pdfio.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-192) · [LMX adapter: document.lm2:100008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100008) · [pdfio-file.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8bccf6e25ad6ec03).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:192 (pdfio: pdfioFileCreateOutput)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-192) · [LMX adapter: document.lm2:100008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100008)

- [`document\pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100045)

  **Call shape [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L100045):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-645)

  Source: [pdfio.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-196) · [LMX adapter: document.lm2:100029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100029) · [pdfio-file.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-646)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dca4b105afdc5e09).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:196 (pdfio: pdfioFileCreateTemporary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-196) · [LMX adapter: document.lm2:100029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100029)

- [`document\pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L100933)

  **Call shape [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L100933):**

  ```lm2
  document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  **C implementation:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-770)

  Source: [pdfio.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-197) · [LMX adapter: document.lm2:100926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100926) · [pdfio-file.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-772)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e47e272a28ab7f2e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:197 (pdfio: pdfioFileFindObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-197) · [LMX adapter: document.lm2:100926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100926)

- [`document\pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L101982)

  **Call shape [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L101982):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-843)

  Source: [pdfio.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-198) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a617f56ae03191bc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:198 (pdfio: pdfioFileGetAuthor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-198) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102059)

  **Call shape [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L102059):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-856)

  Source: [pdfio.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-199) · [LMX adapter: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102049)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_49b3974d4832d03a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:199 (pdfio: pdfioFileGetCatalog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-199) · [LMX adapter: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102049)

- [`document\pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102082)

  **Call shape [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L102082):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-867)

  Source: [pdfio.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-200) · [LMX adapter: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102077) · [pdfio-file.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-868)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dda0ee773c21930c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:200 (pdfio: pdfioFileGetCreationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-200) · [LMX adapter: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102077)

- [`document\pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L101987)

  **Call shape [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L101987):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-879)

  Source: [pdfio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-201) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0baacf83b9eef2e2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:201 (pdfio: pdfioFileGetCreator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-201) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102045)

  **Call shape [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L102045):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-890)

  Source: [pdfio.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-202) · [LMX adapter: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102035)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_81edc6144a9d8934).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:202 (pdfio: pdfioFileGetID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-202) · [LMX adapter: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102035)

- [`document\pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L101992)

  **Call shape [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L101992):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-901)

  Source: [pdfio.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-203) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_191cf252350cbe23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:203 (pdfio: pdfioFileGetKeywords)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-203) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L101997)

  **Call shape [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L101997):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-919)

  Source: [pdfio.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-204) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a3154217aa0ede6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:204 (pdfio: pdfioFileGetLanguage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-204) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102087)

  **Call shape [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L102087):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-930)

  Source: [pdfio.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-205) · [LMX adapter: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102077) · [pdfio-file.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-931)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a2625f64189c0220).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:205 (pdfio: pdfioFileGetModificationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-205) · [LMX adapter: document.lm2:102077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102077)

- [`document\pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102002)

  **Call shape [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L102002):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-942)

  Source: [pdfio.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-206) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d2d1e65c257cc68b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:206 (pdfio: pdfioFileGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-206) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102068)

  **Call shape [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L102068):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-953)

  Source: [pdfio.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-207) · [LMX adapter: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102063) · [pdfio-file.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-954)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_322089d78a78cf0b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:207 (pdfio: pdfioFileGetNumObjs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-207) · [LMX adapter: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102063)

- [`document\pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L100916)

  **Call shape [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L100916):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  **C implementation:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-976)

  Source: [pdfio.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-209) · [LMX adapter: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100909) · [pdfio-file.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_32042c636a7f8331).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:209 (pdfio: pdfioFileGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-209) · [LMX adapter: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100909)

- [`document\pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100869)

  **Call shape [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100869):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  **C implementation:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1009)

  Source: [pdfio.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-211) · [LMX adapter: document.lm2:100862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100862) · [pdfio-file.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1011)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2cf55b91a7bd2ac7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:211 (pdfio: pdfioFileGetPermissions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-211) · [LMX adapter: document.lm2:100862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100862)

- [`document\pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102007)

  **Call shape [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L102007):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1035)

  Source: [pdfio.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-212) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f7dd830c197fdd13).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:212 (pdfio: pdfioFileGetProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-212) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102012)

  **Call shape [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L102012):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1046)

  Source: [pdfio.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-213) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bc819fc664b890e8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:213 (pdfio: pdfioFileGetSubject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-213) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102017)

  **Call shape [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L102017):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1057)

  Source: [pdfio.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-214) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5a1d4e5bcf60b5e4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:214 (pdfio: pdfioFileGetTitle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-214) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102022)

  **Call shape [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102022):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1068)

  Source: [pdfio.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-215) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977) · [pdfio-file.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1069)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_091a2bb6edade493).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:215 (pdfio: pdfioFileGetVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-215) · [LMX adapter: document.lm2:101977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101977)

- [`document\pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L99969)

  **Call shape [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L99969):**

  ```lm2
  document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1113)

  Source: [pdfio.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-216) · [LMX adapter: document.lm2:99956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99956) · [pdfio-file.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1118)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1c0b0a11ed43c41b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:216 (pdfio: pdfioFileOpen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-216) · [LMX adapter: document.lm2:99956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99956)

- [`document\pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100629)

  **Call shape [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L100629):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

  Source: [pdfio.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-217) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623) · [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_03fd6e027cc3f3d9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:217 (pdfio: pdfioFileSetAuthor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-217) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623)

- [`document\pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101012)

  **Call shape [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L101012):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1275)

  Source: [pdfio.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-218) · [LMX adapter: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101006) · [pdfio-file.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1276)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b5e47a2de78ce8d2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:218 (pdfio: pdfioFileSetCreationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-218) · [LMX adapter: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101006)

- [`document\pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100635)

  **Call shape [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L100635):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

  Source: [pdfio.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-219) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623) · [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f9f77c374fa85ccd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:219 (pdfio: pdfioFileSetCreator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-219) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623)

- [`document\pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100641)

  **Call shape [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L100641):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1302)

  Source: [pdfio.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-220) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623) · [pdfio-file.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1303)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_568f9aab629f302c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:220 (pdfio: pdfioFileSetKeywords)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-220) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623)

- [`document\pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100647)

  **Call shape [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L100647):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1323)

  Source: [pdfio.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-221) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623) · [pdfio-file.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1324)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f3d58a5d9e760e7e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:221 (pdfio: pdfioFileSetLanguage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-221) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623)

- [`document\pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101018)

  **Call shape [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L101018):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1336)

  Source: [pdfio.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-222) · [LMX adapter: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101006) · [pdfio-file.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1337)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e19fdbc3fba785f3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:222 (pdfio: pdfioFileSetModificationDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-222) · [LMX adapter: document.lm2:101006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101006)

- [`document\pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100799)

  **Call shape [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L100799):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  **C implementation:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1358)

  Source: [pdfio.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-223) · [LMX adapter: document.lm2:100787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100787) · [pdfio-file.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1361)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c8fa7890f1fc5060).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:223 (pdfio: pdfioFileSetPermissions)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-223) · [LMX adapter: document.lm2:100787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100787)

- [`document\pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100653)

  **Call shape [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L100653):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1393)

  Source: [pdfio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-224) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623) · [pdfio-file.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1394)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a83dc8964710e454).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:224 (pdfio: pdfioFileSetSubject)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-224) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623)

- [`document\pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100659)

  **Call shape [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L100659):**

  ```lm2
  document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

  Source: [pdfio.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-225) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623) · [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e0d9dd90df18127f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:225 (pdfio: pdfioFileSetTitle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-225) · [LMX adapter: document.lm2:100623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100623)

- [`document\pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102130)

  **Call shape [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L102130):**

  ```lm2
  document\pdf\pdfio\pdfioObjClose(input_obj)
  ```

  **C implementation:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-19)

  Source: [pdfio.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-227) · [LMX adapter: document.lm2:102125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102125)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_34c9ef56968a2b02).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:227 (pdfio: pdfioObjClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-227) · [LMX adapter: document.lm2:102125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102125)

- [`document\pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L100893)

  **Call shape [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L100893):**

  ```lm2
  document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  **C implementation:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

  Source: [pdfio.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-228) · [LMX adapter: document.lm2:100886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100886) · [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e7def77c0216898d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:228 (pdfio: pdfioObjCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-228) · [LMX adapter: document.lm2:100886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100886)

- [`document\pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101056)

  **Call shape [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L101056):**

  ```lm2
  document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  **C implementation:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-158)

  Source: [pdfio.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-229) · [LMX adapter: document.lm2:101049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101049) · [pdfio-object.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7a06f2cece8653a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:229 (pdfio: pdfioObjCreateStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-229) · [LMX adapter: document.lm2:101049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101049)

- [`document\pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102139)

  **Call shape [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L102139):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  **C implementation:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-252)

  Source: [pdfio.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-230) · [LMX adapter: document.lm2:102134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102134)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b1d8f3725e17f6ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:230 (pdfio: pdfioObjGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-230) · [LMX adapter: document.lm2:102134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102134)

- [`document\pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102148)

  **Call shape [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L102148):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  **C implementation:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-272)

  Source: [pdfio.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-231) · [LMX adapter: document.lm2:102143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102143)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_58d42c4a492e5772).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:231 (pdfio: pdfioObjGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-231) · [LMX adapter: document.lm2:102143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102143)

- [`document\pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102177)

  **Call shape [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L102177):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  **C implementation:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-303)

  Source: [pdfio.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-232) · [LMX adapter: document.lm2:102172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102172)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0181f98d2d295c21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:232 (pdfio: pdfioObjGetGeneration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-232) · [LMX adapter: document.lm2:102172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102172)

- [`document\pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102163)

  **Call shape [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L102163):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetLength(input_obj)
  ```

  <a id="worked-capi_b90ea813a21b7f01"></a>
  **LMX example · `pdfioObjGetLength`**

  Compare the result of `pdfioObjGetLength` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\pdf\pdfio\pdfioObjGetLength(obj)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pdfio-object.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-314)

  Source: [pdfio.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-233) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b90ea813a21b7f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:233 (pdfio: pdfioObjGetLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-233) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152)

- [`document\pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102097)

  **Call shape [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L102097):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  **C implementation:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-359)

  Source: [pdfio.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-234) · [LMX adapter: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102092)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_53ab49c41b1c5ba9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:234 (pdfio: pdfioObjGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-234) · [LMX adapter: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102092)

- [`document\pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102168)

  **Call shape [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L102168):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  **C implementation:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-379)

  Source: [pdfio.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-235) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6656f1208ec031d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:235 (pdfio: pdfioObjGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-235) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152)

- [`document\pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102102)

  **Call shape [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L102102):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  **C implementation:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-403)

  Source: [pdfio.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-236) · [LMX adapter: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102092)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_347c30898d7522d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:236 (pdfio: pdfioObjGetSubtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-236) · [LMX adapter: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102092)

- [`document\pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102107)

  **Call shape [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L102107):**

  ```lm2
  document\pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  **C implementation:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-433)

  Source: [pdfio.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-237) · [LMX adapter: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102092)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_407e8f1f96cca2c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:237 (pdfio: pdfioObjGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-237) · [LMX adapter: document.lm2:102092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102092)

- [`document\pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101044)

  **Call shape [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101044):**

  ```lm2
  document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  **C implementation:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-562)

  Source: [pdfio.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-238) · [LMX adapter: document.lm2:101037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101037) · [pdfio-object.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-563)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c66df76a41024d38).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:238 (pdfio: pdfioObjOpenStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-238) · [LMX adapter: document.lm2:101037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101037)

### PDF dictionaries and arrays

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `a`, `pdf` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | A dictionary key or array index, assigned value and its length. During dictionary iteration, a callback receives keys along with cb_data. |

- [`document\pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L101962)

  Functions...

  **Call shape [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L101962):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-25)

  Source: [pdfio.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-128) · [LMX adapter: document.lm2:101955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101955) · [pdfio.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-132) · [LMX adapter: document.lm2:101955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101955)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1b3155b96ef3418e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:132 (pdfio: pdfioArrayAppendArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-132) · [LMX adapter: document.lm2:101955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101955)

- [`document\pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100077)

  **Call shape [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L100077):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  **C implementation:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-49)

  Source: [pdfio.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-133) · [LMX adapter: document.lm2:100068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100068) · [pdfio-array.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-50)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a3a65ca1df58d5a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:133 (pdfio: pdfioArrayAppendBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-133) · [LMX adapter: document.lm2:100068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100068)

- [`document\pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100101)

  **Call shape [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L100101):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-87)

  Source: [pdfio.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-134) · [LMX adapter: document.lm2:100094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100094) · [pdfio-array.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f12ec090c48c204c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:134 (pdfio: pdfioArrayAppendBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-134) · [LMX adapter: document.lm2:100094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100094)

- [`document\pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100252)

  **Call shape [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L100252):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-111)

  Source: [pdfio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-135) · [LMX adapter: document.lm2:100245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100245) · [pdfio-array.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-112)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_49584214d88253d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:135 (pdfio: pdfioArrayAppendDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-135) · [LMX adapter: document.lm2:100245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100245)

- [`document\pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100113)

  **Call shape [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L100113):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-135)

  Source: [pdfio.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-136) · [LMX adapter: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100106) · [pdfio-array.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e09a975179ac17a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:136 (pdfio: pdfioArrayAppendDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-136) · [LMX adapter: document.lm2:100106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100106)

- [`document\pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100057)

  **Call shape [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L100057):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-159)

  Source: [pdfio.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-137) · [LMX adapter: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100050) · [pdfio-array.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_13175d3256cdc4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:137 (pdfio: pdfioArrayAppendName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-137) · [LMX adapter: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100050)

- [`document\pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100089)

  **Call shape [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L100089):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-183)

  Source: [pdfio.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-138) · [LMX adapter: document.lm2:100082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100082) · [pdfio-array.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e52d5a6fcb4db201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:138 (pdfio: pdfioArrayAppendNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-138) · [LMX adapter: document.lm2:100082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100082)

- [`document\pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100125)

  **Call shape [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L100125):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-207)

  Source: [pdfio.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-139) · [LMX adapter: document.lm2:100118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100118) · [pdfio-array.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-208)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0659fad67cedef73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:139 (pdfio: pdfioArrayAppendObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-139) · [LMX adapter: document.lm2:100118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100118)

- [`document\pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100811)

  **Call shape [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L100811):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  **C implementation:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-256)

  Source: [pdfio.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-141) · [LMX adapter: document.lm2:100804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100804) · [pdfio-array.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-257)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9b6df76da86683ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:141 (pdfio: pdfioArrayCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-141) · [LMX adapter: document.lm2:100804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100804)

- [`document\pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102040)

  **Call shape [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L102040):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  **C implementation:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-301)

  Source: [pdfio.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-142) · [LMX adapter: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102035)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0a9d87dfcc2ecb2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:142 (pdfio: pdfioArrayCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-142) · [LMX adapter: document.lm2:102035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102035)

- [`document\pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100137)

  **Call shape [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L100137):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

  Source: [pdfio.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-143) · [LMX adapter: document.lm2:100130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100130) · [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ed3b6f95970ba498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:143 (pdfio: pdfioArrayGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-143) · [LMX adapter: document.lm2:100130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100130)

- [`document\pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100240)

  **Call shape [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100240):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  **C implementation:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-421)

  Source: [pdfio.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-144) · [LMX adapter: document.lm2:100231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100231) · [pdfio-array.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-422)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d4c001a8b27eb874).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:144 (pdfio: pdfioArrayGetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-144) · [LMX adapter: document.lm2:100231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100231)

- [`document\pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100176)

  **Call shape [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100176):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

  Source: [pdfio.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-145) · [LMX adapter: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100169) · [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_855bfcc9408afd67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:145 (pdfio: pdfioArrayGetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-145) · [LMX adapter: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100169)

- [`document\pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100226)

  **Call shape [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L100226):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

  Source: [pdfio.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-146) · [LMX adapter: document.lm2:100219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100219) · [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ba3175cdd74c1cd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:146 (pdfio: pdfioArrayGetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-146) · [LMX adapter: document.lm2:100219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100219)

- [`document\pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100204)

  **Call shape [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L100204):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

  Source: [pdfio.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-147) · [LMX adapter: document.lm2:100197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100197) · [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0013afe182a653e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:147 (pdfio: pdfioArrayGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-147) · [LMX adapter: document.lm2:100197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100197)

- [`document\pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100148)

  **Call shape [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L100148):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

  Source: [pdfio.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-148) · [LMX adapter: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100141) · [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b42190da4c35685d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:148 (pdfio: pdfioArrayGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-148) · [LMX adapter: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100141)

- [`document\pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100165)

  **Call shape [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100165):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

  Source: [pdfio.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-149) · [LMX adapter: document.lm2:100158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100158) · [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_644109ee9227e8f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:149 (pdfio: pdfioArrayGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-149) · [LMX adapter: document.lm2:100158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100158)

- [`document\pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100215)

  **Call shape [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L100215):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

  Source: [pdfio.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-150) · [LMX adapter: document.lm2:100208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100208) · [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5a377cfc177162a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:150 (pdfio: pdfioArrayGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-150) · [LMX adapter: document.lm2:100208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100208)

- [`document\pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100193)

  **Call shape [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L100193):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

  Source: [pdfio.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-153) · [LMX adapter: document.lm2:100186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100186) · [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1a762650a2955b6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:153 (pdfio: pdfioArrayGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-153) · [LMX adapter: document.lm2:100186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100186)

- [`document\pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100182)

  **Call shape [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L100182):**

  ```lm2
  document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

  Source: [pdfio.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-154) · [LMX adapter: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100169) · [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8d8fa98a07dbc8d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:154 (pdfio: pdfioArrayRemove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-154) · [LMX adapter: document.lm2:100169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100169)

- [`document\pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100303)

  **Call shape [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L100303):**

  ```lm2
  document\pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

  Source: [pdfio.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-156) · [LMX adapter: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100296) · [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dcea4bff082ebb68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:156 (pdfio: pdfioDictClear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-156) · [LMX adapter: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100296)

- [`document\pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100834)

  **Call shape [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L100834):**

  ```lm2
  document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  **C implementation:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-71)

  Source: [pdfio.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-157) · [LMX adapter: document.lm2:100827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100827) · [pdfio-dict.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_28f401304fa125cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:157 (pdfio: pdfioDictCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-157) · [LMX adapter: document.lm2:100827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100827)

- [`document\pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102054)

  **Call shape [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L102054):**

  ```lm2
  document\pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  **C implementation:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-157)

  Source: [pdfio.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-158) · [LMX adapter: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102049)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e5966116ce8840a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:158 (pdfio: pdfioDictCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-158) · [LMX adapter: document.lm2:102049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102049)

- [`document\pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100337)

  **Call shape [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L100337):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

  Source: [pdfio.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-159) · [LMX adapter: document.lm2:100330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100330) · [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5311a9a5e732262c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:159 (pdfio: pdfioDictGetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-159) · [LMX adapter: document.lm2:100330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100330)

- [`document\pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100540)

  **Call shape [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L100540):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  **C implementation:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

  Source: [pdfio.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-160) · [LMX adapter: document.lm2:100531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100531) · [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ff0235f42d6affb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:160 (pdfio: pdfioDictGetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-160) · [LMX adapter: document.lm2:100531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100531)

- [`document\pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100309)

  **Call shape [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100309):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

  Source: [pdfio.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-161) · [LMX adapter: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100296) · [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9e68e57ff023da41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:161 (pdfio: pdfioDictGetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-161) · [LMX adapter: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100296)

- [`document\pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100359)

  **Call shape [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L100359):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

  Source: [pdfio.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-162) · [LMX adapter: document.lm2:100352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100352) · [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a413c6aa81077318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:162 (pdfio: pdfioDictGetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-162) · [LMX adapter: document.lm2:100352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100352)

- [`document\pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100264)

  **Call shape [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L100264):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

  Source: [pdfio.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-163) · [LMX adapter: document.lm2:100257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100257) · [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2e2523a00a02bf11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:163 (pdfio: pdfioDictGetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-163) · [LMX adapter: document.lm2:100257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100257)

- [`document\pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100579)

  **Call shape [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L100579):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  **C implementation:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

  Source: [pdfio.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-164) · [LMX adapter: document.lm2:100572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100572) · [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7f28308c4830d8da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:164 (pdfio: pdfioDictGetKey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-164) · [LMX adapter: document.lm2:100572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100572)

- [`document\pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100275)

  **Call shape [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L100275):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

  Source: [pdfio.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-165) · [LMX adapter: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100268) · [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_33a23cff58521e3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:165 (pdfio: pdfioDictGetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-165) · [LMX adapter: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100268)

- [`document\pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L101972)

  **Call shape [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L101972):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
  ```

  <a id="worked-capi_2a874837a6573db7"></a>
  **LMX example · `pdfioDictGetNumPairs`**

  Compare the result of `pdfioDictGetNumPairs` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\pdf\pdfio\pdfioDictGetNumPairs(dict)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pdfio-dict.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-427)

  Source: [pdfio.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-166) · [LMX adapter: document.lm2:101967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101967)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a874837a6573db7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:166 (pdfio: pdfioDictGetNumPairs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-166) · [LMX adapter: document.lm2:101967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101967)

- [`document\pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100292)

  **Call shape [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L100292):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

  Source: [pdfio.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-167) · [LMX adapter: document.lm2:100285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100285) · [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e689e203ad953e3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:167 (pdfio: pdfioDictGetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-167) · [LMX adapter: document.lm2:100285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100285)

- [`document\pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100348)

  **Call shape [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L100348):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

  Source: [pdfio.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-168) · [LMX adapter: document.lm2:100341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100341) · [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8d1da5fc2af4030c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:168 (pdfio: pdfioDictGetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-168) · [LMX adapter: document.lm2:100341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100341)

- [`document\pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100326)

  **Call shape [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L100326):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

  Source: [pdfio.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-171) · [LMX adapter: document.lm2:100319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100319) · [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9495b9dd0e11908c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:171 (pdfio: pdfioDictGetType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-171) · [LMX adapter: document.lm2:100319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100319)

- [`document\pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100567)

  **Call shape [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L100567):**

  ```lm2
  document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  **C implementation:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-651)

  Source: [pdfio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-172) · [LMX adapter: document.lm2:100559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100559) · [pdfio-dict.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-653)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a4de7bb3787b64e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:172 (pdfio: pdfioDictIterateKeys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-172) · [LMX adapter: document.lm2:100559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100559)

- [`document\pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100437)

  **Call shape [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L100437):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

  Source: [pdfio.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-173) · [LMX adapter: document.lm2:100428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100428) · [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_de0f585b6029b62d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:173 (pdfio: pdfioDictSetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-173) · [LMX adapter: document.lm2:100428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100428)

- [`document\pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395)

  **Call shape [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L100395):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  **C implementation:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-769)

  Source: [pdfio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-174) · [LMX adapter: document.lm2:100384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100384) · [pdfio-dict.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-770)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_abd578f3f8cadc6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:174 (pdfio: pdfioDictSetBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-174) · [LMX adapter: document.lm2:100384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100384)

- [`document\pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100423)

  **Call shape [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L100423):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

  Source: [pdfio.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-175) · [LMX adapter: document.lm2:100414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100414) · [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_75c769e441c49f6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:175 (pdfio: pdfioDictSetBoolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-175) · [LMX adapter: document.lm2:100414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100414)

- [`document\pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100554)

  **Call shape [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L100554):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

  Source: [pdfio.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-176) · [LMX adapter: document.lm2:100545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100545) · [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e794d9a2ffe9cea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:176 (pdfio: pdfioDictSetDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-176) · [LMX adapter: document.lm2:100545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100545)

- [`document\pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100465)

  **Call shape [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L100465):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

  Source: [pdfio.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-177) · [LMX adapter: document.lm2:100456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100456) · [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dc5e5c51091c2976).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:177 (pdfio: pdfioDictSetDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-177) · [LMX adapter: document.lm2:100456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100456)

- [`document\pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100372)

  **Call shape [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L100372):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

  Source: [pdfio.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-178) · [LMX adapter: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100364) · [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d6c7b222bb8f3fab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:178 (pdfio: pdfioDictSetName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-178) · [LMX adapter: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100364)

- [`document\pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100315)

  **Call shape [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L100315):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

  Source: [pdfio.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-179) · [LMX adapter: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100296) · [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_33fedf66778837c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:179 (pdfio: pdfioDictSetNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-179) · [LMX adapter: document.lm2:100296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100296)

- [`document\pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100409)

  **Call shape [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L100409):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

  Source: [pdfio.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-180) · [LMX adapter: document.lm2:100400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100400) · [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a592f32ef6534d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:180 (pdfio: pdfioDictSetNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-180) · [LMX adapter: document.lm2:100400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100400)

- [`document\pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100479)

  **Call shape [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L100479):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

  Source: [pdfio.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-181) · [LMX adapter: document.lm2:100470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100470) · [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_cebb6605eb8c13ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:181 (pdfio: pdfioDictSetObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-181) · [LMX adapter: document.lm2:100470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100470)

### Content streams

| Arguments | Meaning and use |
| --- | --- |
| `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Read/write bytes and length, or an output string/format. The stream retains its position between successive calls. |

- [`document\pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102246)

  **Call shape [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L102246):**

  ```lm2
  document\pdf\pdfio\pdfioStreamClose(input_st)
  ```

  <a id="worked-capi_b25329a67df41f71"></a>
  **LMX example · `pdfioStreamClose`**

  Record the answer from `pdfioStreamClose` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\pdf\pdfio\pdfioStreamClose(st)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pdfio-stream.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-28)

  Source: [pdfio.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-244) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b25329a67df41f71).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:244 (pdfio: pdfioStreamClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-244) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101661)

  **Call shape [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L101661):**

  ```lm2
  document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-347)

  Source: [pdfio.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-245) · [LMX adapter: document.lm2:101654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101654) · [pdfio-stream.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-348)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_73b1d76620870f54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:245 (pdfio: pdfioStreamConsume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-245) · [LMX adapter: document.lm2:101654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101654)

- [`document\pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101649)

  **Call shape [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L101649):**

  ```lm2
  document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  **C implementation:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-395)

  Source: [pdfio.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-246) · [LMX adapter: document.lm2:101640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101640) · [pdfio-stream.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-397)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a2721e1c2d10c5d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:246 (pdfio: pdfioStreamGetToken)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-246) · [LMX adapter: document.lm2:101640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101640)

- [`document\pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101628)

  **Call shape [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L101628):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-661)

  Source: [pdfio.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-247) · [LMX adapter: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101619) · [pdfio-stream.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-662)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f1b50d6a0e77034a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:247 (pdfio: pdfioStreamPeek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-247) · [LMX adapter: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101619)

- [`document\pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Call form `pdfioStreamPrintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-712)

  Source: [pdfio.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-248) · [LMX description: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-242) · [pdfio-stream.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-714)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:248 (pdfio: pdfioStreamPrintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-248) · [LMX description: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-242)

- [`document\pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101099)

  **Call shape [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L101099):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  **C implementation:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-760)

  Source: [pdfio.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-250) · [LMX adapter: document.lm2:101092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101092) · [pdfio-stream.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-761)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_be635a34b8fe5100).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:250 (pdfio: pdfioStreamPuts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-250) · [LMX adapter: document.lm2:101092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101092)

- [`document\pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101635)

  **Call shape [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L101635):**

  ```lm2
  document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-780)

  Source: [pdfio.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-251) · [LMX adapter: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101619) · [pdfio-stream.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-782)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_37f9b05a7022d43a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:251 (pdfio: pdfioStreamRead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-251) · [LMX adapter: document.lm2:101619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101619)

- [`document\pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101159)

  **Call shape [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L101159):**

  ```lm2
  document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-846)

  Source: [pdfio.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-252) · [LMX adapter: document.lm2:101150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101150) · [pdfio-stream.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-848)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b62dbe94266a35d7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:252 (pdfio: pdfioStreamWrite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-252) · [LMX adapter: document.lm2:101150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101150)

### Geometry and content state

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |

- [`document\pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99523)

  Add a cubic bezier curve to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99523):**

  ```lm2
  document\pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1805)

  Source: [pdfgen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-335) · [LMX adapter: document.lm2:99502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99502) · [pdfgen.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-351) · [LMX adapter: document.lm2:99502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99502)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_1a17667a1f85af20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:351 (pdfgen: pdf_add_cubic_bezier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-351) · [LMX adapter: document.lm2:99502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99502)

- [`document\pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99569)

  Add an ellipse to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L99569):**

  ```lm2
  document\pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  **C implementation:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1899)

  Source: [pdfgen.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-391) · [LMX adapter: document.lm2:99551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99551) · [pdfgen.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-404) · [LMX adapter: document.lm2:99551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99551)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_f413221b3703a0f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:404 (pdfgen: pdf_add_ellipse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-404) · [LMX adapter: document.lm2:99551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99551)

- [`document\pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99480)

  Add an outline polygon to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L99480):**

  ```lm2
  document\pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1992)

  Source: [pdfgen.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-456) · [LMX adapter: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99449) · [pdfgen.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-467) · [LMX adapter: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99449)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_989a3135dd634eb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:467 (pdfgen: pdf_add_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-467) · [LMX adapter: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99449)

- [`document\pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99593)

  Add a quadratic bezier curve to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L99593):**

  ```lm2
  document\pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1827)

  Source: [pdfgen.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-356) · [LMX adapter: document.lm2:99574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99574) · [pdfgen.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-370) · [LMX adapter: document.lm2:99574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99574)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_7c342e1cfffe64f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:370 (pdfgen: pdf_add_quadratic_bezier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-370) · [LMX adapter: document.lm2:99574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99574)

- [`document\pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101145)

  PDF content drawing functions...

  **Call shape [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L101145):**

  ```lm2
  document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  **C implementation:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-484)

  Source: [pdfio-content.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-71) · [LMX adapter: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101135) · [pdfio-content.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-72) · [LMX adapter: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101135)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe05d65dab9bdebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:72 (pdfio: pdfioContentBeginMarked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-72) · [LMX adapter: document.lm2:101135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101135)

- [`document\pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102196)

  **Call shape [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L102196):**

  ```lm2
  document\pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  **C implementation:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-567)

  Source: [pdfio-content.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-75) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191) · [pdfio-content.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-568)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2931cb3a9b38fa9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:75 (pdfio: pdfioContentEndMarked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-75) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101596)

  **Call shape [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L101596):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  **C implementation:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-606)

  Source: [pdfio-content.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-78) · [LMX adapter: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101589) · [pdfio-content.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-608)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e76f9d4d5575d852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:78 (pdfio: pdfioContentMatrixConcat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-78) · [LMX adapter: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101589)

- [`document\pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101296)

  **Call shape [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L101296):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  **C implementation:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-638)

  Source: [pdfio-content.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-80) · [LMX adapter: document.lm2:101288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101288) · [pdfio-content.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-639)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a35cc59cd2011c96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:80 (pdfio: pdfioContentMatrixScale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-80) · [LMX adapter: document.lm2:101288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101288)

- [`document\pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101308)

  **Call shape [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L101308):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  **C implementation:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-652)

  Source: [pdfio-content.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-81) · [LMX adapter: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101300) · [pdfio-content.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-653)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f3e2895601f52d91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:81 (pdfio: pdfioContentMatrixTranslate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-81) · [LMX adapter: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101300)

- [`document\pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102211)

  **Call shape [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L102211):**

  ```lm2
  document\pdf\pdfio\pdfioContentRestore(input_st)
  ```

  **C implementation:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-785)

  Source: [pdfio-content.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-90) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191) · [pdfio-content.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-786)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b98461d5b6852b6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:90 (pdfio: pdfioContentRestore)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-90) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102216)

  **Call shape [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L102216):**

  ```lm2
  document\pdf\pdfio\pdfioContentSave(input_st)
  ```

  <a id="worked-capi_4f83d7353c43eb0f"></a>
  **LMX example · `pdfioContentSave`**

  Record the answer from `pdfioContentSave` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\pdf\pdfio\pdfioContentSave(st)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pdfio-content.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-797)

  Source: [pdfio-content.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-91) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_4f83d7353c43eb0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:91 (pdfio: pdfioContentSave)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-91) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101182)

  **Call shape [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L101182):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  **C implementation:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-916)

  Source: [pdfio-content.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-99) · [LMX adapter: document.lm2:101175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101175) · [pdfio-content.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-918)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_717bc506cd33f850).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:99 (pdfio: pdfioContentSetFlatness)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-99) · [LMX adapter: document.lm2:101175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101175)

- [`document\pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101233)

  **Call shape [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L101233):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  **C implementation:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-968)

  Source: [pdfio-content.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-103) · [LMX adapter: document.lm2:101226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101226) · [pdfio-content.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-970)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6dbd35187854ac98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:103 (pdfio: pdfioContentSetMiterLimit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-103) · [LMX adapter: document.lm2:101226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101226)

### Fonts and supporting data

| Arguments | Meaning and use |
| --- | --- |
| `font` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `font`, `s`, `size` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L99986)

  Functions...

  **Call shape [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L99986):**

  ```lm2
  document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  **C implementation:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-342)

  Source: [ttf.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-79) · [LMX adapter: document.lm2:99974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99974) · [ttf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-83) · [LMX adapter: document.lm2:99974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99974)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7cc0b7c7aa248637).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:83 (pdfio: ttfCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-83) · [LMX adapter: document.lm2:99974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99974)

- [`document\pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100003)

  **Call shape [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L100003):**

  ```lm2
  document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  **C implementation:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

  Source: [ttf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-84) · [LMX adapter: document.lm2:99991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99991) · [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ca483cd1b5c50341).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:84 (pdfio: ttfCreateData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-84) · [LMX adapter: document.lm2:99991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99991)

- [`document\pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102367)

  **Call shape [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L102367):**

  ```lm2
  document\pdf\pdfio\ttfDelete(input_font)
  ```

  **C implementation:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-415)

  Source: [ttf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-85) · [LMX adapter: document.lm2:102363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102363)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ebe7fc22008a296f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:85 (pdfio: ttfDelete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-85) · [LMX adapter: document.lm2:102363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102363)

- [`document\pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102289)

  **Call shape [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L102289):**

  ```lm2
  document\pdf\pdfio\ttfGetAscent(input_font)
  ```

  **C implementation:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-452)

  Source: [ttf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-86) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_507901e4d377d1b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:86 (pdfio: ttfGetAscent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-86) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

- [`document\pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101713)

  **Call shape [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L101713):**

  ```lm2
  document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  **C implementation:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-467)

  Source: [ttf.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-87) · [LMX adapter: document.lm2:101706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101706) · [ttf.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-468)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3a08f36611769fa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:87 (pdfio: ttfGetBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-87) · [LMX adapter: document.lm2:101706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101706)

- [`document\pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101701)

  **Call shape [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L101701):**

  ```lm2
  document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  **C implementation:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

  Source: [ttf.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-88) · [LMX adapter: document.lm2:101694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101694) · [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_76b2cc8cc8b4439f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:88 (pdfio: ttfGetCMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-88) · [LMX adapter: document.lm2:101694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101694)

- [`document\pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102256)

  **Call shape [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L102256):**

  ```lm2
  document\pdf\pdfio\ttfGetCopyright(input_font)
  ```

  **C implementation:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-526)

  Source: [ttf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-90) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_913a7cbf7661a70c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:90 (pdfio: ttfGetCopyright)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-90) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

- [`document\pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102299)

  **Call shape [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L102299):**

  ```lm2
  document\pdf\pdfio\ttfGetDescent(input_font)
  ```

  **C implementation:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-537)

  Source: [ttf.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-91) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ea56518d38e0bb4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:91 (pdfio: ttfGetDescent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-91) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

- [`document\pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101677)

  **Call shape [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L101677):**

  ```lm2
  document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  **C implementation:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-554)

  Source: [ttf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-92) · [LMX adapter: document.lm2:101666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101666) · [ttf.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-558)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_486997861e5fab56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:92 (pdfio: ttfGetExtents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-92) · [LMX adapter: document.lm2:101666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101666)

- [`document\pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102261)

  **Call shape [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L102261):**

  ```lm2
  document\pdf\pdfio\ttfGetFamily(input_font)
  ```

  **C implementation:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-650)

  Source: [ttf.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-93) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_757474180b249c6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:93 (pdfio: ttfGetFamily)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-93) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

- [`document\pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102280)

  **Call shape [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L102280):**

  ```lm2
  document\pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  **C implementation:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-661)

  Source: [ttf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-94) · [LMX adapter: document.lm2:102275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102275)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_67c414ed3a794da3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:94 (pdfio: ttfGetItalicAngle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-94) · [LMX adapter: document.lm2:102275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102275)

- [`document\pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102266)

  **Call shape [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L102266):**

  ```lm2
  document\pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  **C implementation:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-705)

  Source: [ttf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-98) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251) · [ttf.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-706)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0fc0d18ddc682644).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:98 (pdfio: ttfGetPostScriptName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-98) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

- [`document\pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102341)

  **Call shape [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L102341):**

  ```lm2
  document\pdf\pdfio\ttfGetStretch(input_font)
  ```

  **C implementation:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-717)

  Source: [ttf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-99) · [LMX adapter: document.lm2:102336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102336)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5e93d65b5c61f2d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:99 (pdfio: ttfGetStretch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-99) · [LMX adapter: document.lm2:102336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102336)

- [`document\pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102350)

  **Call shape [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L102350):**

  ```lm2
  document\pdf\pdfio\ttfGetStyle(input_font)
  ```

  **C implementation:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-728)

  Source: [ttf.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-100) · [LMX adapter: document.lm2:102345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102345)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_59d3d98e69266d4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:100 (pdfio: ttfGetStyle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-100) · [LMX adapter: document.lm2:102345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102345)

- [`document\pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102271)

  **Call shape [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L102271):**

  ```lm2
  document\pdf\pdfio\ttfGetVersion(input_font)
  ```

  <a id="worked-capi_fe09e61d9d12d481"></a>
  **LMX example · `ttfGetVersion`**

  Save the address returned by `ttfGetVersion` and check it before accessing the data.

  ```lm2
  const: @char: address := document\pdf\pdfio\ttfGetVersion(font)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ttf.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-739)

  Source: [ttf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-101) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe09e61d9d12d481).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:101 (pdfio: ttfGetVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-101) · [LMX adapter: document.lm2:102251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102251)

- [`document\pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102359)

  **Call shape [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L102359):**

  ```lm2
  document\pdf\pdfio\ttfGetWeight(input_font)
  ```

  **C implementation:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-750)

  Source: [ttf.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-103) · [LMX adapter: document.lm2:102354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_58213007a1871420).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:103 (pdfio: ttfGetWeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-103) · [LMX adapter: document.lm2:102354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102354)

- [`document\pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102323)

  **Call shape [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L102323):**

  ```lm2
  document\pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  **C implementation:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-796)

  Source: [ttf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-105) · [LMX adapter: document.lm2:102318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102318)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_977f09f213b685a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:105 (pdfio: ttfIsFixedPitch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-105) · [LMX adapter: document.lm2:102318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102318)

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Page number/source page, parameter dictionary and rotation angle. Decode selects decoding of an opened page stream; ch is used for character width. |

- [`document\pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99815)

  Add a new page to the given pdf

  **Result:** new page object

  **Call shape [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L99815):**

  ```lm2
  document\pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  **C implementation:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-816)

  Source: [pdfgen.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-251) · [LMX adapter: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99808) · [pdfgen.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-256) · [LMX adapter: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99808)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_268c763fd31be329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:256 (pdfgen: pdf_append_page)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-256) · [LMX adapter: document.lm2:99808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99808)

- [`document\pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99796)

  Retrieves a PDF document height

  **Result:** height of PDF document (in points)

  **Call shape [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L99796):**

  ```lm2
  document\pdf\pdfgen\pdf_height(input_pdf)
  ```

  <a id="worked-capi_0664010e65fe2217"></a>
  **LMX example · `pdf_height`**

  Measure how far the result of `pdf_height` lies from `reference`.

  ```lm2
  float: observed := document\pdf\pdfgen\pdf_height(pdf), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-758)

  Source: [pdfgen.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-237) · [LMX adapter: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99789) · [pdfgen.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-242) · [LMX adapter: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99789)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0664010e65fe2217).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:242 (pdfgen: pdf_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-242) · [LMX adapter: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99789)

- [`document\pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99497)

  Adjust the width/height of a specific page

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L99497):**

  ```lm2
  document\pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  **C implementation:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-831)

  Source: [pdfgen.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-258) · [LMX adapter: document.lm2:99485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99485) · [pdfgen.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-266) · [LMX adapter: document.lm2:99485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99485)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_6c560ee1679af1ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:266 (pdfgen: pdf_page_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-266) · [LMX adapter: document.lm2:99485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99485)

- [`document\pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99803)

  Retrieves a PDF document width

  **Result:** width of PDF document (in points)

  **Call shape [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L99803):**

  ```lm2
  document\pdf\pdfgen\pdf_width(input_pdf)
  ```

  **C implementation:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-753)

  Source: [pdfgen.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-244) · [LMX adapter: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99789) · [pdfgen.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-249) · [LMX adapter: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99789)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_69504dbf1022ce9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:249 (pdfgen: pdf_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-249) · [LMX adapter: document.lm2:99789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99789)

- [`document\pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L101951)

  **Call shape [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L101951):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  **C implementation:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-545)

  Source: [pdfio.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-151) · [LMX adapter: document.lm2:101946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101946)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_98004f45defe6c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:151 (pdfio: pdfioArrayGetSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-151) · [LMX adapter: document.lm2:101946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101946)

- [`document\pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101171)

  **Call shape [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L101171):**

  ```lm2
  document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  **C implementation:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-619)

  Source: [pdfio-content.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-79) · [LMX adapter: document.lm2:101164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101164) · [pdfio-content.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-621)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2403ecd85f2ab93d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:79 (pdfio: pdfioContentMatrixRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-79) · [LMX adapter: document.lm2:101164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101164)

- [`document\pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L100857)

  TODO: Add number, array, string, etc. versions of pdfioFileCreateObject?

  **Call shape [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L100857):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  **C implementation:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-513)

  Source: [pdfio.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-193) · [LMX adapter: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100849) · [pdfio.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-194) · [LMX adapter: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100849)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_74341e051cc26654).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:194 (pdfio: pdfioFileCreatePage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-194) · [LMX adapter: document.lm2:100849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100849)

  <a id="scenario-more_data_pdfio_metadata"></a>
  **Save a PDF and read its metadata**

  Create a one-page PDF titled Field notes with explicit page dimensions. Even an empty page stream must be closed before closing the document.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  PdfioMetadata:
      return: int
      run:
          document\pdf\pdfio\pdfio_rect_t: box
          box\x1 := 0
          box\y1 := 0
          box\x2 := 200
          box\y2 := 100
          @document\pdf\pdfio\pdfio_file_t: file := document\pdf\pdfioFileCreate("notes.pdf", "1.7", @box, @box, 0, 0)
          Standard\assert(file != 0)
          document\pdf\pdfioFileSetTitle(file, "Field notes")
          @document\pdf\pdfio\pdfio_dict_t: page := document\pdf\pdfioDictCreate(file)
          Standard\assert(page != 0)
          @document\pdf\pdfio\pdfio_stream_t: stream := document\pdf\pdfioFileCreatePage(file, page)
          Standard\assert(stream != 0)
          Standard\assert(document\pdf\pdfioStreamClose(stream))
          Standard\assert(document\pdf\pdfioFileClose(file))
          file := document\pdf\pdfioFileOpen("notes.pdf", 0, 0, 0, 0)
          Standard\assert(file != 0)
          Standard\assert(document\pdf\pdfioFileGetNumPages(file) = 1 && Standard\strcmp(document\pdf\pdfioFileGetTitle(file), "Field notes") = 0)
          Standard\assert(document\pdf\pdfioFileClose(file))
          Standard\assert(Standard\remove("notes.pdf") = 0)
          Standard\puts("PDF title: Field notes; pages: 1")
          return: 0
  ```

  Reopen the PDF and check its title and page count. The title string belongs to the open file, so compare it before closing and deleting the PDF.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.lm3&lang=en&ref=main#line-1)

- [`document\pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102073)

  **Call shape [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L102073):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-965)

  Source: [pdfio.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-208) · [LMX adapter: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102063)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0f84f2a6e707f7fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:208 (pdfio: pdfioFileGetNumPages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-208) · [LMX adapter: document.lm2:102063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102063)

- [`document\pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L100922)

  **Call shape [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L100922):**

  ```lm2
  document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  **C implementation:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-991)

  Source: [pdfio.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-210) · [LMX adapter: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100909) · [pdfio-file.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-992)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2ab1f53e766b754d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:210 (pdfio: pdfioFileGetPage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-210) · [LMX adapter: document.lm2:100909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100909)

- [`document\pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L100904)

  **Call shape [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L100904):**

  ```lm2
  document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  **C implementation:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

  Source: [pdfio.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-240) · [LMX adapter: document.lm2:100897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100897) · [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3083fee127addc05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:240 (pdfio: pdfioPageCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-240) · [LMX adapter: document.lm2:100897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100897)

- [`document\pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102186)

  **Call shape [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L102186):**

  ```lm2
  document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  **C implementation:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-141)

  Source: [pdfio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-241) · [LMX adapter: document.lm2:102181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102181) · [pdfio-page.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1e072020267469b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:241 (pdfio: pdfioPageGetNumStreams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-241) · [LMX adapter: document.lm2:102181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102181)

- [`document\pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101070)

  **Call shape [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L101070):**

  ```lm2
  document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  **C implementation:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-162)

  Source: [pdfio.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-242) · [LMX adapter: document.lm2:101061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101061) · [pdfio-page.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_efb75499db865525).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:242 (pdfio: pdfioPageOpenStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-242) · [LMX adapter: document.lm2:101061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101061)

- [`document\pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102294)

  **Call shape [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L102294):**

  ```lm2
  document\pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  **C implementation:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-493)

  Source: [ttf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-89) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_758866442027eea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:89 (pdfio: ttfGetCapHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-89) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

- [`document\pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101689)

  **Call shape [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L101689):**

  ```lm2
  document\pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  **C implementation:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-761)

  Source: [ttf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-102) · [LMX adapter: document.lm2:101682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101682) · [ttf.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-762)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_50a773a03e338300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:102 (pdfio: ttfGetWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-102) · [LMX adapter: document.lm2:101682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101682)

- [`document\pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102314)

  **Call shape [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L102314):**

  ```lm2
  document\pdf\pdfio\ttfGetXHeight(input_font)
  ```

  **C implementation:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-785)

  Source: [ttf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-104) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_46f241ec40a24c41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:104 (pdfio: ttfGetXHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-104) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

<a id="example-capi_69504dbf1022ce9e"></a>
### LMX example · `pdf_width`

Create a PDF document 300 points wide and 200 points high. Leave a 20-point margin on each side.

```lm2
TextWidth:
    const: @document\pdf\pdfgen\struct_pdf_doc: page
    return: float
    run:
        float: width := document\pdf\pdfgen\pdf_width(page)
        return: width - 40.0
```

Subtracting both margins gives a text width of 260 points. The document need not be saved first.

[`pdf_width`](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_69504dbf1022ce9e) · [Reference inputs](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L67)

**Practical examples**

- [Build a PDF page containing text](../../docs/core_catalog/bindings/help/documents_pdfgen.md#scenario-more_data_pdfgen_page)

<a id="example-capi_98004f45defe6c26"></a>
### LMX example · `pdfioArrayGetSize`

Create an array in an open PDF and append 1 and 2 with `pdfioArrayAppendNumber`. Find the number of readable elements.

```lm2
PdfArraySize:
    @document\pdf\pdfio\pdfio_array_t: numbers
    return: size_t
    run:
        return: document\pdf\pdfio\pdfioArrayGetSize(numbers)
```

The size is 2. The last element has zero-based index 1.

[`pdfioArrayGetSize`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_98004f45defe6c26) · [Reference inputs](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L54) · [Call check](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L68)

**Practical examples**

- [Save a PDF and read its metadata](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#scenario-more_data_pdfio_metadata)

<a id="purpose-text"></a>
## Text and fonts

Select a font, size and placement settings before writing text. Width measurement supports alignment and wrapping; the selected text interface determines string encoding.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `font`, `dict`, `page`, `a`, `obj` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `tx`, `ty`, `xoff`, `yoff`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `unicode`, `font`, `s`, `size`, `name`, `text`, `spacing`, `font_name` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document\pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99444)

  Add a text string to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L99444):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  **C implementation:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1338)

  Source: [pdfgen.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-285) · [LMX adapter: document.lm2:99427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99427) · [pdfgen.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-296) · [LMX adapter: document.lm2:99427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99427)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_030ad8ee2780a076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:296 (pdfgen: pdf_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-296) · [LMX adapter: document.lm2:99427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99427)

- [`document\pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99422)

  Add a text string to the document, making it wrap if it is too long

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L99422):**

  ```lm2
  document\pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  **C implementation:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1675)

  Source: [pdfgen.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-300) · [LMX adapter: document.lm2:99399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99399) · [pdfgen.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-315) · [LMX adapter: document.lm2:99399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99399)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_8fc3a9675c1fc27c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:315 (pdfgen: pdf_add_text_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-315) · [LMX adapter: document.lm2:99399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99399)

- [`document\pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99380)

  Calculate the width of a given string in the current font

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L99380):**

  ```lm2
  document\pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  **C implementation:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1654)

  Source: [pdfgen.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-220) · [LMX adapter: document.lm2:99364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99364) · [pdfgen.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-234) · [LMX adapter: document.lm2:99364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99364)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_c6041e80ea268b49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:234 (pdfgen: pdf_get_font_text_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-234) · [LMX adapter: document.lm2:99364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99364)

- [`document\pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99359)

  Sets the font to use for text objects. Default value is Times-Roman if this function is not called.

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L99359):**

  ```lm2
  document\pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the font to use for text objects. Default value is Times-Roman if this function is not called.

  Note: The font selection should be done before text is output, and will remain until pdf_set_font is called again.

  </details>

  **C implementation:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-789)

  Source: [pdfgen.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-205) · [LMX adapter: document.lm2:99347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99347) · [pdfgen.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-218) · [LMX adapter: document.lm2:99347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99347)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_5281e01e5fb4f699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:218 (pdfgen: pdf_set_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-218) · [LMX adapter: document.lm2:99347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99347)

- [`document\pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100063)

  **Call shape [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L100063):**

  ```lm2
  document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-232)

  Source: [pdfio.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-140) · [LMX adapter: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100050) · [pdfio-array.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d88155222432ef01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:140 (pdfio: pdfioArrayAppendString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-140) · [LMX adapter: document.lm2:100050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100050)

- [`document\pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100154)

  **Call shape [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L100154):**

  ```lm2
  document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

  Source: [pdfio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-152) · [LMX adapter: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100141) · [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ad8f8df992374a2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:152 (pdfio: pdfioArrayGetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-152) · [LMX adapter: document.lm2:100141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100141)

- [`document\pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101266)

  **Call shape [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L101266):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  **C implementation:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1066)

  Source: [pdfio-content.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-110) · [LMX adapter: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101259) · [pdfio-content.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1068)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6401884f7c91839b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:110 (pdfio: pdfioContentSetTextCharacterSpacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-110) · [LMX adapter: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101259)

- [`document\pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101113)

  **Call shape [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L101113):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  **C implementation:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1079)

  Source: [pdfio-content.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-111) · [LMX adapter: document.lm2:101104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101104) · [pdfio-content.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_03b7d4f811c0fc36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:111 (pdfio: pdfioContentSetTextFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-111) · [LMX adapter: document.lm2:101104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101104)

- [`document\pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101222)

  **Call shape [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L101222):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  **C implementation:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1093)

  Source: [pdfio-content.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-112) · [LMX adapter: document.lm2:101215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101215) · [pdfio-content.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1095)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_29f7c0baad9d8d47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:112 (pdfio: pdfioContentSetTextLeading)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-112) · [LMX adapter: document.lm2:101215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101215)

- [`document\pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101602)

  **Call shape [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L101602):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  **C implementation:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1106)

  Source: [pdfio-content.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-113) · [LMX adapter: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101589) · [pdfio-content.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1108)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_4da7e77588c4850a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:113 (pdfio: pdfioContentSetTextMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-113) · [LMX adapter: document.lm2:101589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101589)

- [`document\pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101614)

  **Call shape [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L101614):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  **C implementation:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1119)

  Source: [pdfio-content.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-114) · [LMX adapter: document.lm2:101607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101607) · [pdfio-content.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1121)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3f51cac8b6bee61d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:114 (pdfio: pdfioContentSetTextRenderingMode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-114) · [LMX adapter: document.lm2:101607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101607)

- [`document\pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101255)

  **Call shape [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L101255):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  **C implementation:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1132)

  Source: [pdfio-content.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-115) · [LMX adapter: document.lm2:101248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101248) · [pdfio-content.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1134)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_50dd6ba19cf64f1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:115 (pdfio: pdfioContentSetTextRise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-115) · [LMX adapter: document.lm2:101248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101248)

- [`document\pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101272)

  **Call shape [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L101272):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  **C implementation:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1145)

  Source: [pdfio-content.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-116) · [LMX adapter: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101259) · [pdfio-content.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1147)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_27099eb5337c6964).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:116 (pdfio: pdfioContentSetTextWordSpacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-116) · [LMX adapter: document.lm2:101259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101259)

- [`document\pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101244)

  **Call shape [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L101244):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  **C implementation:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1158)

  Source: [pdfio-content.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-117) · [LMX adapter: document.lm2:101237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101237) · [pdfio-content.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2ba44347923507e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:117 (pdfio: pdfioContentSetTextXScaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-117) · [LMX adapter: document.lm2:101237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101237)

- [`document\pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102226)

  **Call shape [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L102226):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  **C implementation:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1182)

  Source: [pdfio-content.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-119) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191) · [pdfio-content.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1183)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bd3e56e483ff65c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:119 (pdfio: pdfioContentTextBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-119) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102231)

  **Call shape [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L102231):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  **C implementation:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1194)

  Source: [pdfio-content.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-120) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_08756c8eda5dfd77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:120 (pdfio: pdfioContentTextEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-120) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101032)

  **Call shape [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L101032):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  **C implementation:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1211)

  Source: [pdfio-content.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-121) · [LMX adapter: document.lm2:101023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101023) · [pdfio-content.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7c49212f4010fba2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:121 (pdfio: pdfioContentTextMeasure)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-121) · [LMX adapter: document.lm2:101023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101023)

- [`document\pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101315)

  **Call shape [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L101315):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  **C implementation:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1339)

  Source: [pdfio-content.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-122) · [LMX adapter: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101300) · [pdfio-content.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1340)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a9729c147729077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:122 (pdfio: pdfioContentTextMoveLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-122) · [LMX adapter: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101300)

- [`document\pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101322)

  **Call shape [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101322):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  **C implementation:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1353)

  Source: [pdfio-content.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-123) · [LMX adapter: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101300) · [pdfio-content.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_103b6013ebcf958c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:123 (pdfio: pdfioContentTextMoveTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-123) · [LMX adapter: document.lm2:101300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101300)

- [`document\pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102236)

  **Call shape [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L102236):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  **C implementation:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1369)

  Source: [pdfio-content.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-124) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191) · [pdfio-content.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1370)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_24b7490dcaf81833).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:124 (pdfio: pdfioContentTextNewLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-124) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101492)

  **Call shape [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L101492):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  **C implementation:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1402)

  Source: [pdfio-content.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-125) · [LMX adapter: document.lm2:101480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101480) · [pdfio-content.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1405)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_239f77af6a6b69bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:125 (pdfio: pdfioContentTextNewLineShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-125) · [LMX adapter: document.lm2:101480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101480)

- [`document\pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Call form `pdfioContentTextNewLineShowf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1452)

  Source: [pdfio-content.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-126) · [LMX description: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-136) · [pdfio-content.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1455)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:126 (pdfio: pdfioContentTextNewLineShowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-126) · [LMX description: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-136)

- [`document\pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102241)

  **Call shape [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L102241):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  **C implementation:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1383)

  Source: [pdfio-content.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-127) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191) · [pdfio-content.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1384)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_75cd13b37193d279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:127 (pdfio: pdfioContentTextNextLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-127) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101542)

  **Call shape [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L101542):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  **C implementation:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1483)

  Source: [pdfio-content.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-128) · [LMX adapter: document.lm2:101533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101533) · [pdfio-content.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1486)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_56b6686b30dd04be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:128 (pdfio: pdfioContentTextShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-128) · [LMX adapter: document.lm2:101533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101533)

- [`document\pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101560)

  **Call shape [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L101560):**

  ```lm2
  document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  **C implementation:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1549)

  Source: [pdfio-content.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-130) · [LMX adapter: document.lm2:101547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101547) · [pdfio-content.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1554)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_55c177b6b7717180).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:130 (pdfio: pdfioContentTextShowJustified)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-130) · [LMX adapter: document.lm2:101547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101547)

- [`document\pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Call form `pdfioContentTextShowf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1512)

  Source: [pdfio-content.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-129) · [LMX description: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-140) · [pdfio-content.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1515)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:129 (pdfio: pdfioContentTextShowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-129) · [LMX description: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-140)

- [`document\pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100281)

  **Call shape [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L100281):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

  Source: [pdfio.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-170) · [LMX adapter: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100268) · [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_450b4d135b979dfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:170 (pdfio: pdfioDictGetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-170) · [LMX adapter: document.lm2:100268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100268)

- [`document\pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100379)

  **Call shape [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L100379):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

  Source: [pdfio.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-183) · [LMX adapter: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100364) · [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0ca0e8a64b666478).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:183 (pdfio: pdfioDictSetString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-183) · [LMX adapter: document.lm2:100364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100364)

- [`document\pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Call form `pdfioDictSetStringf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1026)

  Source: [pdfio.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-184) · [LMX description: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-169) · [pdfio-dict.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1027)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:184 (pdfio: pdfioDictSetStringf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-184) · [LMX description: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-169)

- [`document\pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100591)

  **Call shape [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L100591):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  **C implementation:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1708)

  Source: [pdfio-content.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-134) · [LMX adapter: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100584) · [pdfio-content.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1710)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8970ad8773ffa630).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:134 (pdfio: pdfioFileCreateFontObjFromBase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-134) · [LMX adapter: document.lm2:100584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100584)

- [`document\pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100770)

  **Call shape [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100770):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  **C implementation:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1768)

  Source: [pdfio-content.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-135) · [LMX adapter: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-content.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1770)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_62d9dbc86026d62f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:135 (pdfio: pdfioFileCreateFontObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-135) · [LMX adapter: document.lm2:100759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)

- [`document\pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100704)

  **Call shape [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100704):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  **C implementation:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1843)

  Source: [pdfio-content.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-136) · [LMX adapter: document.lm2:100695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100695) · [pdfio-content.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1845)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_541b7818418f4d20).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:136 (pdfio: pdfioFileCreateFontObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-136) · [LMX adapter: document.lm2:100695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100695)

- [`document\pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100619)

  **Call shape [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L100619):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  **C implementation:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-592)

  Source: [pdfio.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-195) · [LMX adapter: document.lm2:100612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100612) · [pdfio-file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-593)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_abf103b33629f376).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:195 (pdfio: pdfioFileCreateStringObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-195) · [LMX adapter: document.lm2:100612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100612)

- [`document\pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100492)

  **Call shape [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L100492):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  **C implementation:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2379)

  Source: [pdfio-content.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-149) · [LMX adapter: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100483) · [pdfio-content.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2380)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_594e29f8a624b1d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:149 (pdfio: pdfioPageDictAddFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-149) · [LMX adapter: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100483)

- [`document\pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101504)

  **Call shape [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L101504):**

  ```lm2
  document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  **C implementation:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-740)

  Source: [pdfio.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-249) · [LMX adapter: document.lm2:101497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101497) · [pdfio-stream.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9577cb75de8d6e2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:249 (pdfio: pdfioStreamPutChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-249) · [LMX adapter: document.lm2:101497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101497)

- [`document\pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100608)

  **Call shape [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L100608):**

  ```lm2
  document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  **C implementation:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-717)

  Source: [pdfio.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-254) · [LMX adapter: document.lm2:100601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100601) · [pdfio-string.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8f39231666704616).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:254 (pdfio: pdfioStringCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-254) · [LMX adapter: document.lm2:100601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100601)

- [`document\pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Call form `pdfioStringCreatef`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-793)

  Source: [pdfio.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-255) · [LMX description: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-248) · [pdfio-string.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:255 (pdfio: pdfioStringCreatef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-255) · [LMX description: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-248)

- [`document\pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102304)

  **Call shape [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L102304):**

  ```lm2
  document\pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  **C implementation:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-672)

  Source: [ttf.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-95) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c1df1181096df88e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:95 (pdfio: ttfGetMaxChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-95) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

- [`document\pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102309)

  **Call shape [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L102309):**

  ```lm2
  document\pdf\pdfio\ttfGetMinChar(input_font)
  ```

  **C implementation:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-683)

  Source: [ttf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-96) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_80748c972ef52cd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:96 (pdfio: ttfGetMinChar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-96) · [LMX adapter: document.lm2:102284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102284)

- [`document\pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102332)

  **Call shape [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L102332):**

  ```lm2
  document\pdf\pdfio\ttfGetNumFonts(input_font)
  ```

  <a id="worked-capi_2dc6f4ffcce21db2"></a>
  **LMX example · `ttfGetNumFonts`**

  Compare the result of `ttfGetNumFonts` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\pdf\pdfio\ttfGetNumFonts(font)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [ttf.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-694)

  Source: [ttf.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-97) · [LMX adapter: document.lm2:102327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102327)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2dc6f4ffcce21db2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:97 (pdfio: ttfGetNumFonts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-97) · [LMX adapter: document.lm2:102327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102327)

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | RGB/CMYK components, color-space settings or an array of drawing commands with its operation count. |

- [`document\pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99761)

  Add a barcode to the document

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L99761):**

  ```lm2
  document\pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  **C implementation:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2237)

  Source: [pdfgen.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-507) · [LMX adapter: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99741) · [pdfgen.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-520) · [LMX adapter: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99741)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_2c32cb1db1b808a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:520 (pdfgen: pdf_add_barcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-520) · [LMX adapter: document.lm2:99741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99741)

- [`document\pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99717)

  Add a circle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L99717):**

  ```lm2
  document\pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  **C implementation:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1948)

  Source: [pdfgen.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-408) · [LMX adapter: document.lm2:99700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99700) · [pdfgen.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-420) · [LMX adapter: document.lm2:99700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99700)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b30090617c8d9753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:420 (pdfgen: pdf_add_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-420) · [LMX adapter: document.lm2:99700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99700)

- [`document\pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99784)

  Add a custom path to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L99784):**

  ```lm2
  document\pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  **C implementation:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1840)

  Source: [pdfgen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-375) · [LMX adapter: document.lm2:99766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99766) · [pdfgen.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-386) · [LMX adapter: document.lm2:99766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99766)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_ca42ffc3b9d6c9a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:386 (pdfgen: pdf_add_custom_path)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-386) · [LMX adapter: document.lm2:99766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99766)

- [`document\pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99467)

  Add a filled polygon to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L99467):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2013)

  Source: [pdfgen.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-471) · [LMX adapter: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99449) · [pdfgen.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-482) · [LMX adapter: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99449)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_75e90b0934ed70ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:482 (pdfgen: pdf_add_filled_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-482) · [LMX adapter: document.lm2:99449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99449)

- [`document\pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99681)

  Add a filled rectangle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99681):**

  ```lm2
  document\pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1974)

  Source: [pdfgen.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-440) · [LMX adapter: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99664) · [pdfgen.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-452) · [LMX adapter: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99664)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b2271a8e19431571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:452 (pdfgen: pdf_add_filled_rectangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-452) · [LMX adapter: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99664)

- [`document\pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99660)

  Add a line to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L99660):**

  ```lm2
  document\pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1786)

  Source: [pdfgen.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-320) · [LMX adapter: document.lm2:99643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99643) · [pdfgen.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-332) · [LMX adapter: document.lm2:99643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99643)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_02378b6a48c3d7be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:332 (pdfgen: pdf_add_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-332) · [LMX adapter: document.lm2:99643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99643)

- [`document\pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99695)

  Add an outline rectangle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L99695):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1956)

  Source: [pdfgen.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-424) · [LMX adapter: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99664) · [pdfgen.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-436) · [LMX adapter: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99664)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0fc9f8b49fc9e63b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:436 (pdfgen: pdf_add_rectangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-436) · [LMX adapter: document.lm2:99664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99664)

- [`document\pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99617)

  Add a raw 24 bit per pixel RGB buffer as an image to the document

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L99617):**

  ```lm2
  document\pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  **C implementation:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2502)

  Source: [pdfgen.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-541) · [LMX adapter: document.lm2:99598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99598) · [pdfgen.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-554) · [LMX adapter: document.lm2:99598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99598)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_61b9e555f702f33d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:554 (pdfgen: pdf_add_rgb24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-554) · [LMX adapter: document.lm2:99598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99598)

- [`document\pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L100882)

  Functions...

  **Call shape [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L100882):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Color array functions...

  </details>

  **C implementation:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-200)

  Source: [pdfio-content.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-60) · [LMX adapter: document.lm2:100874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100874) · [pdfio-content.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-65) · [LMX adapter: document.lm2:100874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100874)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6a19a7e1fd01e939).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:65 (pdfio: pdfioArrayCreateColorFromICCObj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-65) · [LMX adapter: document.lm2:100874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100874)

- [`document\pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L100965)

  **Call shape [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L100965):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  **C implementation:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-227)

  Source: [pdfio-content.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-66) · [LMX adapter: document.lm2:100952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100952) · [pdfio-content.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0cc06e5fcf141931).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:66 (pdfio: pdfioArrayCreateColorFromMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-66) · [LMX adapter: document.lm2:100952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100952)

- [`document\pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L100947)

  **Call shape [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L100947):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  **C implementation:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-313)

  Source: [pdfio-content.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-67) · [LMX adapter: document.lm2:100938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100938) · [pdfio-content.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-316)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d8c292ef14facb46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:67 (pdfio: pdfioArrayCreateColorFromPalette)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-67) · [LMX adapter: document.lm2:100938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100938)

- [`document\pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L100987)

  **Call shape [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L100987):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  **C implementation:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-343)

  Source: [pdfio-content.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-68) · [LMX adapter: document.lm2:100970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100970) · [pdfio-content.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-353)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c0d0ef9dd3498f50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:68 (pdfio: pdfioArrayCreateColorFromPrimaries)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-68) · [LMX adapter: document.lm2:100970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100970)

- [`document\pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101001)

  **Call shape [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L101001):**

  ```lm2
  document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  **C implementation:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-419)

  Source: [pdfio-content.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-69) · [LMX adapter: document.lm2:100992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100992) · [pdfio-content.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-422)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b18764a8e7aae02e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:69 (pdfio: pdfioArrayCreateColorFromStandard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-69) · [LMX adapter: document.lm2:100992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100992)

- [`document\pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101516)

  **Call shape [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L101516):**

  ```lm2
  document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  **C implementation:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-529)

  Source: [pdfio-content.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-73) · [LMX adapter: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101509) · [pdfio-content.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-531)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_736ccbbdc5748892).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:73 (pdfio: pdfioContentClip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-73) · [LMX adapter: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101509)

- [`document\pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101522)

  **Call shape [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L101522):**

  ```lm2
  document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  **C implementation:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-579)

  Source: [pdfio-content.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-76) · [LMX adapter: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101509) · [pdfio-content.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-581)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_62290b2cd4956539).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:76 (pdfio: pdfioContentFill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-76) · [LMX adapter: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101509)

- [`document\pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101528)

  **Call shape [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L101528):**

  ```lm2
  document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  **C implementation:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-592)

  Source: [pdfio-content.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-77) · [LMX adapter: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101509) · [pdfio-content.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-594)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8a825eddf831991a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:77 (pdfio: pdfioContentFillAndStroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-77) · [LMX adapter: document.lm2:101509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101509)

- [`document\pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102201)

  **Call shape [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L102201):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  **C implementation:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-666)

  Source: [pdfio-content.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-82) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191) · [pdfio-content.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-667)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2b074edc7cba1d7b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:82 (pdfio: pdfioContentPathClose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-82) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101475)

  **Call shape [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L101475):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  **C implementation:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-678)

  Source: [pdfio-content.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-83) · [LMX adapter: document.lm2:101463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101463) · [pdfio-content.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-679)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2400790a543ab6c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:83 (pdfio: pdfioContentPathCurve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-83) · [LMX adapter: document.lm2:101463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101463)

- [`document\pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101430)

  **Call shape [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L101430):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  **C implementation:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-696)

  Source: [pdfio-content.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-84) · [LMX adapter: document.lm2:101420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101420) · [pdfio-content.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-697)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_05c139fa17f813f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:84 (pdfio: pdfioContentPathCurve13)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-84) · [LMX adapter: document.lm2:101420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101420)

- [`document\pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101444)

  **Call shape [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L101444):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  **C implementation:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-712)

  Source: [pdfio-content.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-85) · [LMX adapter: document.lm2:101434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101434) · [pdfio-content.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-713)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_59db04057fa6c94d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:85 (pdfio: pdfioContentPathCurve23)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-85) · [LMX adapter: document.lm2:101434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101434)

- [`document\pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102206)

  **Call shape [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L102206):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  **C implementation:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-730)

  Source: [pdfio-content.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-86) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_142547a1f5f81c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:86 (pdfio: pdfioContentPathEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-86) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101334)

  **Call shape [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L101334):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  **C implementation:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-741)

  Source: [pdfio-content.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-87) · [LMX adapter: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101326) · [pdfio-content.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-742)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6dc1da7d167950b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:87 (pdfio: pdfioContentPathLineTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-87) · [LMX adapter: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101326)

- [`document\pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101341)

  **Call shape [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L101341):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  **C implementation:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-755)

  Source: [pdfio-content.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-88) · [LMX adapter: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101326) · [pdfio-content.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7151ed5598ab2762).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:88 (pdfio: pdfioContentPathMoveTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-88) · [LMX adapter: document.lm2:101326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101326)

- [`document\pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101458)

  **Call shape [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L101458):**

  ```lm2
  document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  **C implementation:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-769)

  Source: [pdfio-content.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-89) · [LMX adapter: document.lm2:101448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101448) · [pdfio-content.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-774)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_21145a614bd24101).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:89 (pdfio: pdfioContentPathRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-89) · [LMX adapter: document.lm2:101448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101448)

- [`document\pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101355)

  **Call shape [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L101355):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  **C implementation:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-811)

  Source: [pdfio-content.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-92) · [LMX adapter: document.lm2:101346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101346) · [pdfio-content.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-815)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_69971e4747beb8d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:92 (pdfio: pdfioContentSetDashPattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-92) · [LMX adapter: document.lm2:101346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101346)

- [`document\pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101407)

  **Call shape [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101407):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **C implementation:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-831)

  Source: [pdfio-content.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-93) · [LMX adapter: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101397) · [pdfio-content.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-833)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f23cadd76c510abc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:93 (pdfio: pdfioContentSetFillColorDeviceCMYK)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-93) · [LMX adapter: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101397)

- [`document\pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101193)

  **Call shape [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101193):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-847)

  Source: [pdfio-content.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-94) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186) · [pdfio-content.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-849)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5c45572c435e16bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:94 (pdfio: pdfioContentSetFillColorDeviceGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-94) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186)

- [`document\pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101368)

  **Call shape [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101368):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-860)

  Source: [pdfio-content.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-95) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359) · [pdfio-content.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-864)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0941b04df0008f97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:95 (pdfio: pdfioContentSetFillColorDeviceRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-95) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359)

- [`document\pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101199)

  **Call shape [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L101199):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-875)

  Source: [pdfio-content.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-96) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186) · [pdfio-content.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-877)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3617514c1a1f72d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:96 (pdfio: pdfioContentSetFillColorGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-96) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186)

- [`document\pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101376)

  **Call shape [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101376):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-888)

  Source: [pdfio-content.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-97) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359) · [pdfio-content.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-892)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6fa5184ba3e03fa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:97 (pdfio: pdfioContentSetFillColorRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-97) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359)

- [`document\pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101082)

  **Call shape [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101082):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  **C implementation:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-903)

  Source: [pdfio-content.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-98) · [LMX adapter: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101075) · [pdfio-content.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-905)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_14e2a08904d3f6f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:98 (pdfio: pdfioContentSetFillColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-98) · [LMX adapter: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101075)

- [`document\pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101572)

  **Call shape [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L101572):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  **C implementation:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-929)

  Source: [pdfio-content.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-100) · [LMX adapter: document.lm2:101565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101565) · [pdfio-content.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-931)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a1aa5ddfe4ff2e85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:100 (pdfio: pdfioContentSetLineCap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-100) · [LMX adapter: document.lm2:101565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101565)

- [`document\pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101584)

  **Call shape [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L101584):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  **C implementation:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-942)

  Source: [pdfio-content.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-101) · [LMX adapter: document.lm2:101577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101577) · [pdfio-content.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-944)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_71e76462834d4d55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:101 (pdfio: pdfioContentSetLineJoin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-101) · [LMX adapter: document.lm2:101577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101577)

- [`document\pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101283)

  **Call shape [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L101283):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  **C implementation:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-955)

  Source: [pdfio-content.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-102) · [LMX adapter: document.lm2:101276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101276) · [pdfio-content.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-956)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_eb2a06a86ad24845).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:102 (pdfio: pdfioContentSetLineWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-102) · [LMX adapter: document.lm2:101276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101276)

- [`document\pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101416)

  **Call shape [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L101416):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **C implementation:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-981)

  Source: [pdfio-content.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-104) · [LMX adapter: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101397) · [pdfio-content.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-983)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_326b2d5f095e7a9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:104 (pdfio: pdfioContentSetStrokeColorDeviceCMYK)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-104) · [LMX adapter: document.lm2:101397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101397)

- [`document\pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101205)

  **Call shape [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L101205):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-997)

  Source: [pdfio-content.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-105) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186) · [pdfio-content.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-999)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8edeff5831e9d58b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:105 (pdfio: pdfioContentSetStrokeColorDeviceGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-105) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186)

- [`document\pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101384)

  **Call shape [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L101384):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1010)

  Source: [pdfio-content.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-106) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359) · [pdfio-content.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1014)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_453b81892e90f9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:106 (pdfio: pdfioContentSetStrokeColorDeviceRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-106) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359)

- [`document\pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101211)

  **Call shape [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L101211):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1025)

  Source: [pdfio-content.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-107) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186) · [pdfio-content.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1027)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8e84516cba91447b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:107 (pdfio: pdfioContentSetStrokeColorGray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-107) · [LMX adapter: document.lm2:101186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101186)

- [`document\pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101392)

  **Call shape [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L101392):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1038)

  Source: [pdfio-content.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-108) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359) · [pdfio-content.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1042)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c4ab5b17c9b3613d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:108 (pdfio: pdfioContentSetStrokeColorRGB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-108) · [LMX adapter: document.lm2:101359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101359)

- [`document\pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101088)

  **Call shape [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L101088):**

  ```lm2
  document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  **C implementation:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1053)

  Source: [pdfio-content.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-109) · [LMX adapter: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101075) · [pdfio-content.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1055)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe6fac3cc55937cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:109 (pdfio: pdfioContentSetStrokeColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-109) · [LMX adapter: document.lm2:101075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101075)

- [`document\pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102221)

  **Call shape [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L102221):**

  ```lm2
  document\pdf\pdfio\pdfioContentStroke(input_st)
  ```

  <a id="worked-capi_67d88a5d3f4d66eb"></a>
  **LMX example · `pdfioContentStroke`**

  Record the answer from `pdfioContentStroke` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\pdf\pdfio\pdfioContentStroke(st)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pdfio-content.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1171)

  Source: [pdfio-content.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-118) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_67d88a5d3f4d66eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:118 (pdfio: pdfioContentStroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-118) · [LMX adapter: document.lm2:102191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102191)

- [`document\pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100513)

  **Call shape [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L100513):**

  ```lm2
  document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  **C implementation:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

  Source: [pdfio.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-169) · [LMX adapter: document.lm2:100504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100504) · [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_01ea15476b91ddce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:169 (pdfio: pdfioDictGetRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-169) · [LMX adapter: document.lm2:100504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100504)

- [`document\pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100526)

  **Call shape [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L100526):**

  ```lm2
  document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

  Source: [pdfio.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-182) · [LMX adapter: document.lm2:100517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100517) · [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6091de99c0c3604e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:182 (pdfio: pdfioDictSetRect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-182) · [LMX adapter: document.lm2:100517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100517)

- [`document\pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100451)

  Page dictionary helpers...

  **Call shape [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L100451):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  **C implementation:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2333)

  Source: [pdfio-content.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-147) · [LMX adapter: document.lm2:100441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100441) · [pdfio-content.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-148) · [LMX adapter: document.lm2:100441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100441)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0636184d04090281).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:148 (pdfio: pdfioPageDictAddColorSpace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-148) · [LMX adapter: document.lm2:100441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100441)

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Source pixels with dimensions/channel count or an image file. Alpha describes transparency; interpolate selects interpolation when scaling. |

- [`document\pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99546)

  Add image data as an image to the document. Image data must be one of: JPEG, PNG, PPM or BMP formats

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L99546):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  **C implementation:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2803)

  Source: [pdfgen.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-524) · [LMX adapter: document.lm2:99528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99528) · [pdfgen.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-537) · [LMX adapter: document.lm2:99528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99528)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_36152f0243ee3de4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:537 (pdfgen: pdf_add_image_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-537) · [LMX adapter: document.lm2:99528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99528)

- [`document\pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99638)

  Add an image file as an image to the document. Support image formats: JPEG, PNG, BMP & PPM

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L99638):**

  ```lm2
  document\pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  **C implementation:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2829)

  Source: [pdfgen.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-558) · [LMX adapter: document.lm2:99622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99622) · [pdfgen.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-570) · [LMX adapter: document.lm2:99622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99622)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_6f284dd1c94adb4f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:570 (pdfgen: pdf_add_image_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-570) · [LMX adapter: document.lm2:99622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99622)

- [`document\pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101130)

  **Call shape [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L101130):**

  ```lm2
  document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  **C implementation:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-545)

  Source: [pdfio-content.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-74) · [LMX adapter: document.lm2:101118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101118) · [pdfio-content.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-551)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f804db2d77f5232a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:74 (pdfio: pdfioContentDrawImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-74) · [LMX adapter: document.lm2:101118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101118)

- [`document\pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100754)

  **Call shape [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L100754):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  **C implementation:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2076)

  Source: [pdfio-content.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-139) · [LMX adapter: document.lm2:100738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100738) · [pdfio-content.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2083)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bcd8ecace4475d34).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:139 (pdfio: pdfioFileCreateImageObjFromData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-139) · [LMX adapter: document.lm2:100738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100738)

- [`document\pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100691)

  **Call shape [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L100691):**

  ```lm2
  document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  **C implementation:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2141)

  Source: [pdfio-content.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-140) · [LMX adapter: document.lm2:100682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100682) · [pdfio-content.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2143)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a680ea7c40fe031f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:140 (pdfio: pdfioFileCreateImageObjFromFile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-140) · [LMX adapter: document.lm2:100682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100682)

- [`document\pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102158)

  Image object helpers...

  **Call shape [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L102158):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
  ```

  <a id="worked-capi_663a1ea8da87e7af"></a>
  **LMX example · `pdfioImageGetBytesPerLine`**

  Compare the result of `pdfioImageGetBytesPerLine` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\pdf\pdfio\pdfioImageGetBytesPerLine(obj)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pdfio-content.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2221)

  Source: [pdfio-content.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-142) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152) · [pdfio-content.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-143) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_663a1ea8da87e7af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:143 (pdfio: pdfioImageGetBytesPerLine)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-143) · [LMX adapter: document.lm2:102152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102152)

- [`document\pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102116)

  **Call shape [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L102116):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  **C implementation:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2293)

  Source: [pdfio-content.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-144) · [LMX adapter: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102111)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e08c9a4261551b90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:144 (pdfio: pdfioImageGetHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-144) · [LMX adapter: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102111)

- [`document\pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102121)

  **Call shape [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L102121):**

  ```lm2
  document\pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  **C implementation:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2307)

  Source: [pdfio-content.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-145) · [LMX adapter: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102111)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a8bfb63f2398818a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:145 (pdfio: pdfioImageGetWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-145) · [LMX adapter: document.lm2:102111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102111)

- [`document\pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100499)

  **Call shape [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L100499):**

  ```lm2
  document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  **C implementation:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2422)

  Source: [pdfio-content.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-150) · [LMX adapter: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100483) · [pdfio-content.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2423)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a7de139d690938e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:150 (pdfio: pdfioPageDictAddImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-150) · [LMX adapter: document.lm2:100483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100483)

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `parent`, `name`, `page` | Parent bookmark, caption and target page. Parent determines the new entry’s place in the navigation tree. |

- [`document\pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99736)

  Add a bookmark to the document

  **Result:** < 0 on failure, new bookmark id on success

  **Call shape [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L99736):**

  ```lm2
  document\pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  <a id="worked-capi_03b8acb9845478f8"></a>
  **LMX example · `pdf_add_bookmark`**

  Compare the result of `pdf_add_bookmark` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1179)

  Source: [pdfgen.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-486) · [LMX adapter: document.lm2:99722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99722) · [pdfgen.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-496) · [LMX adapter: document.lm2:99722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99722)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_03b8acb9845478f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfgen.h:496 (pdfgen: pdf_add_bookmark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-496) · [LMX adapter: document.lm2:99722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99722)

[All operator groups](../operators.en.md)
