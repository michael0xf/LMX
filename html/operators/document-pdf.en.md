# PDF documents

PDF documents — the PDFGen and PDFio libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.pdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PDFGen | [Help](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_pdfgen.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L97171) | Create PDF documents, pages, text and vector graphics. |
| PDFio | [Help](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L97797) | PDF reading and writing with file-owned dictionaries, arrays, objects and streams. |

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

- [`document.pdf\pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L97694)

  Acknowledge an outstanding pdf error

  **Call shape [`pdf_clear_err`](../../docs/core_catalog/bindings/document.lm2#L97694):**

  ```lm2
  document.pdf\pdfgen\pdf_clear_err(input_pdf)
  ```

  **C implementation:** [pdfgen.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-574)

  Source: [pdfgen.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-199) · [LMX adapter: document.lm2:97689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97689) · [pdfgen.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-203) · [LMX adapter: document.lm2:97689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97689)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b1892ab295be00ea).

  <a id="reading-method-capi_b1892ab295be00ea"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_create`](../../docs/core_catalog/bindings/document.lm2#L97185)

  Create a new PDF object, with the given page width/height

  **Result:** PDF document object, or NULL on failure

  **Call shape [`pdf_create`](../../docs/core_catalog/bindings/document.lm2#L97185):**

  ```lm2
  document.pdf\pdfgen\pdf_create(input_width input_height input_info)
  ```

  **C implementation:** [pdfgen.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-686)

  Source: [pdfgen.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-174) · [LMX adapter: document.lm2:97175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97175) · [pdfgen.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-182) · [LMX adapter: document.lm2:97175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97175)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_500e16312f328667).

  <a id="reading-method-capi_500e16312f328667"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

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
          pdfDocument :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdf_create(200, 100, 0)
          width :float
          signature :[5]char
          file :@standard.File standard.tmpfile()
          standard.assert(pdfDocument != 0 && file != 0)
          standard.assert(document.pdf\pdf_set_font(pdfDocument, "Courier") = 0)
          page :@document.pdf\pdfgen\struct_pdf_object document.pdf\pdf_append_page(pdfDocument)
          standard.assert(page != 0)
          standard.assert(document.pdf\pdf_add_text(pdfDocument, page, "Hello", 10, 20, 50, documents_pdfgen.PDF_BLACK()) = 0)
          standard.assert(document.pdf\pdf_get_font_text_width(pdfDocument, "Courier", "Hello", 10, @width) = 0 && width > 29.95 && width < 29.97)
          standard.assert(document.pdf\pdf_save_file(pdfDocument, file) = 0)
          standard.rewind(file)
          standard.assert(standard.fread(@signature[0], 1, 5, file) = 5 && standard.memcmp(@signature[0], "%PDF-", 5) = 0)
          standard.assert(standard.fclose(file) = 0)
          document.pdf\pdf_destroy(pdfDocument)
          standard.puts("PDF page: 200 x 100; text width: 29.96")
          return: 0
  ```

  At font size 10, the computed width of Hello is about 29.96 points. The saved stream starts with %PDF-; close the file and release the document after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfgen_page.lm3&lang=en&ref=main#line-1)

- [`document.pdf\pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L97700)

  Destroy the pdf object, and all of its associated memory

  **Call shape [`pdf_destroy`](../../docs/core_catalog/bindings/document.lm2#L97700):**

  ```lm2
  document.pdf\pdfgen\pdf_destroy(input_pdf)
  ```

  **C implementation:** [pdfgen.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-763)

  Source: [pdfgen.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-185) · [LMX adapter: document.lm2:97689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97689) · [pdfgen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-189) · [LMX adapter: document.lm2:97689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97689)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_3c5cd83b84fc9838).

  <a id="reading-method-capi_3c5cd83b84fc9838"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L97199)

  Retrieve the error message if any operation fails

  **Result:** NULL if no error message, string description of error otherwise

  **Call shape [`pdf_get_err`](../../docs/core_catalog/bindings/document.lm2#L97199):**

  ```lm2
  document.pdf\pdfgen\pdf_get_err(input_pdf input_errval)
  ```

  **C implementation:** [pdfgen.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-563)

  Source: [pdfgen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-191) · [LMX adapter: document.lm2:97190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97190) · [pdfgen.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-197) · [LMX adapter: document.lm2:97190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97190)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_fd5d2c46593ba029).

  <a id="reading-method-capi_fd5d2c46593ba029"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_save`](../../docs/core_catalog/bindings/document.lm2#L97213)

  Save the given pdf document to the supplied filename.

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_save`](../../docs/core_catalog/bindings/document.lm2#L97213):**

  ```lm2
  document.pdf\pdfgen\pdf_save(input_pdf input_filename)
  ```

  <a id="worked-capi_eb75225f4319609c"></a>
  **LMX example · `pdf_save`**

  The fragment creates a document and saves it as moon.pdf.

  ```lm2
  pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdfgen\pdf_create(200 100 0)
  filename :[]char "moon.pdf\0"
  document.pdf\pdfgen\pdf_save(pdf @filename[0])
  ```

  Check the save result. Successful file writing does not replace font, reading-order or print checks; release the document separately afterwards.

  **C implementation:** [pdfgen.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1130)

  Source: [pdfgen.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-269) · [LMX adapter: document.lm2:97204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97204) · [pdfgen.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-275) · [LMX adapter: document.lm2:97204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97204)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_eb75225f4319609c).

  <a id="reading-method-capi_eb75225f4319609c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L97264)

  Save the given pdf document to the given FILE output

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_save_file`](../../docs/core_catalog/bindings/document.lm2#L97264):**

  ```lm2
  document.pdf\pdfgen\pdf_save_file(input_pdf input_fp)
  ```

  **C implementation:** [pdfgen.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1080)

  Source: [pdfgen.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-277) · [LMX adapter: document.lm2:97255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97255) · [pdfgen.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-283) · [LMX adapter: document.lm2:97255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97255)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0d0fae05dbd2b55f).

  <a id="reading-method-capi_0d0fae05dbd2b55f"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L98540)

  Resource helpers...

  **Call shape [`pdfioFileAddOutputIntent`](../../docs/core_catalog/bindings/document.lm2#L98540):**

  ```lm2
  document.pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
  ```

  **C implementation:** [pdfio-content.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1606)

  Source: [pdfio-content.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-132) · [LMX adapter: document.lm2:98527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98527) · [pdfio-content.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-133) · [LMX adapter: document.lm2:98527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98527)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7079aad292a6be4e).

  <a id="reading-method-capi_7079aad292a6be4e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L99666)

  **Call shape [`pdfioFileClose`](../../docs/core_catalog/bindings/document.lm2#L99666):**

  ```lm2
  document.pdf\pdfio\pdfioFileClose(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-113)

  Source: [pdfio.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-186) · [LMX adapter: document.lm2:99661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99661)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8c7d83320cc8b4b1).

  <a id="reading-method-capi_8c7d83320cc8b4b1"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L97814)

  **Call shape [`pdfioFileCreate`](../../docs/core_catalog/bindings/document.lm2#L97814):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-224)

  Source: [pdfio.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-187) · [LMX adapter: document.lm2:97801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97801) · [pdfio-file.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-228)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9bd08d6935a5b5fe).

  <a id="reading-method-capi_9bd08d6935a5b5fe"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L98685)

  **Call shape [`pdfioFileCreateArrayObj`](../../docs/core_catalog/bindings/document.lm2#L98685):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
  ```

  **C implementation:** [pdfio-file.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-273)

  Source: [pdfio.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-188) · [LMX adapter: document.lm2:98678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98678) · [pdfio-file.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-275)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_83678cc67e2bdbe3).

  <a id="reading-method-capi_83678cc67e2bdbe3"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98596)

  **Call shape [`pdfioFileCreateICCObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98596):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
  ```

  **C implementation:** [pdfio-content.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1927)

  Source: [pdfio-content.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-137) · [LMX adapter: document.lm2:98586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98586) · [pdfio-content.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1929)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9660ffe5004b27a6).

  <a id="reading-method-capi_9660ffe5004b27a6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98581)

  **Call shape [`pdfioFileCreateICCObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98581):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
  ```

  **C implementation:** [pdfio-content.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1981)

  Source: [pdfio-content.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-138) · [LMX adapter: document.lm2:98572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98572) · [pdfio-content.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1983)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_732da73ede054eeb).

  <a id="reading-method-capi_732da73ede054eeb"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L98460)

  **Call shape [`pdfioFileCreateNameObj`](../../docs/core_catalog/bindings/document.lm2#L98460):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
  ```

  **C implementation:** [pdfio-file.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-301)

  Source: [pdfio.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-189) · [LMX adapter: document.lm2:98447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98447) · [pdfio-file.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-303)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b0a89d4f8e4e2c25).

  <a id="reading-method-capi_b0a89d4f8e4e2c25"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L98645)

  **Call shape [`pdfioFileCreateNumberObj`](../../docs/core_catalog/bindings/document.lm2#L98645):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
  ```

  **C implementation:** [pdfio-file.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-332)

  Source: [pdfio.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-190) · [LMX adapter: document.lm2:98638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98638) · [pdfio-file.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_537d048bcaa53a6a).

  <a id="reading-method-capi_537d048bcaa53a6a"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L98708)

  **Call shape [`pdfioFileCreateObj`](../../docs/core_catalog/bindings/document.lm2#L98708):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
  ```

  **C implementation:** [pdfio-file.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-355)

  Source: [pdfio.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-191) · [LMX adapter: document.lm2:98701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98701) · [pdfio-file.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2c92acc93ae015b4).

  <a id="reading-method-capi_2c92acc93ae015b4"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L97887)

  **Call shape [`pdfioFileCreateOutput`](../../docs/core_catalog/bindings/document.lm2#L97887):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-493)

  Source: [pdfio.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-192) · [LMX adapter: document.lm2:97871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97871) · [pdfio-file.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8bccf6e25ad6ec03).

  <a id="reading-method-capi_8bccf6e25ad6ec03"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L97908)

  **Call shape [`pdfioFileCreateTemporary`](../../docs/core_catalog/bindings/document.lm2#L97908):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-645)

  Source: [pdfio.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-196) · [LMX adapter: document.lm2:97892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97892) · [pdfio-file.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-646)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dca4b105afdc5e09).

  <a id="reading-method-capi_dca4b105afdc5e09"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L98796)

  **Call shape [`pdfioFileFindObj`](../../docs/core_catalog/bindings/document.lm2#L98796):**

  ```lm2
  document.pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
  ```

  **C implementation:** [pdfio-file.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-770)

  Source: [pdfio.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-197) · [LMX adapter: document.lm2:98789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98789) · [pdfio-file.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-772)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e47e272a28ab7f2e).

  <a id="reading-method-capi_e47e272a28ab7f2e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L99617)

  **Call shape [`pdfioFileGetAuthor`](../../docs/core_catalog/bindings/document.lm2#L99617):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetAuthor(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-843)

  Source: [pdfio.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-198) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a617f56ae03191bc).

  <a id="reading-method-capi_a617f56ae03191bc"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L99694)

  **Call shape [`pdfioFileGetCatalog`](../../docs/core_catalog/bindings/document.lm2#L99694):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetCatalog(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-856)

  Source: [pdfio.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-199) · [LMX adapter: document.lm2:99684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99684)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_49b3974d4832d03a).

  <a id="reading-method-capi_49b3974d4832d03a"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L99717)

  **Call shape [`pdfioFileGetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L99717):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-867)

  Source: [pdfio.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-200) · [LMX adapter: document.lm2:99712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99712) · [pdfio-file.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-868)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dda0ee773c21930c).

  <a id="reading-method-capi_dda0ee773c21930c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L99622)

  **Call shape [`pdfioFileGetCreator`](../../docs/core_catalog/bindings/document.lm2#L99622):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetCreator(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-879)

  Source: [pdfio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-201) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0baacf83b9eef2e2).

  <a id="reading-method-capi_0baacf83b9eef2e2"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L99680)

  **Call shape [`pdfioFileGetID`](../../docs/core_catalog/bindings/document.lm2#L99680):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetID(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-890)

  Source: [pdfio.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-202) · [LMX adapter: document.lm2:99670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99670)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_81edc6144a9d8934).

  <a id="reading-method-capi_81edc6144a9d8934"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L99627)

  **Call shape [`pdfioFileGetKeywords`](../../docs/core_catalog/bindings/document.lm2#L99627):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetKeywords(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-901)

  Source: [pdfio.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-203) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_191cf252350cbe23).

  <a id="reading-method-capi_191cf252350cbe23"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L99632)

  **Call shape [`pdfioFileGetLanguage`](../../docs/core_catalog/bindings/document.lm2#L99632):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetLanguage(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-919)

  Source: [pdfio.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-204) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a3154217aa0ede6).

  <a id="reading-method-capi_2a3154217aa0ede6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L99722)

  **Call shape [`pdfioFileGetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L99722):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-930)

  Source: [pdfio.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-205) · [LMX adapter: document.lm2:99712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99712) · [pdfio-file.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-931)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a2625f64189c0220).

  <a id="reading-method-capi_a2625f64189c0220"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L99637)

  **Call shape [`pdfioFileGetName`](../../docs/core_catalog/bindings/document.lm2#L99637):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetName(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-942)

  Source: [pdfio.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-206) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d2d1e65c257cc68b).

  <a id="reading-method-capi_d2d1e65c257cc68b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L99703)

  **Call shape [`pdfioFileGetNumObjs`](../../docs/core_catalog/bindings/document.lm2#L99703):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-953)

  Source: [pdfio.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-207) · [LMX adapter: document.lm2:99698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99698) · [pdfio-file.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-954)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_322089d78a78cf0b).

  <a id="reading-method-capi_322089d78a78cf0b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L98779)

  **Call shape [`pdfioFileGetObj`](../../docs/core_catalog/bindings/document.lm2#L98779):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
  ```

  **C implementation:** [pdfio-file.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-976)

  Source: [pdfio.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-209) · [LMX adapter: document.lm2:98772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98772) · [pdfio-file.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-977)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_32042c636a7f8331).

  <a id="reading-method-capi_32042c636a7f8331"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98732)

  **Call shape [`pdfioFileGetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98732):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
  ```

  **C implementation:** [pdfio-file.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1009)

  Source: [pdfio.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-211) · [LMX adapter: document.lm2:98725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98725) · [pdfio-file.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1011)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2cf55b91a7bd2ac7).

  <a id="reading-method-capi_2cf55b91a7bd2ac7"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L99642)

  **Call shape [`pdfioFileGetProducer`](../../docs/core_catalog/bindings/document.lm2#L99642):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetProducer(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1035)

  Source: [pdfio.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-212) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f7dd830c197fdd13).

  <a id="reading-method-capi_f7dd830c197fdd13"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L99647)

  **Call shape [`pdfioFileGetSubject`](../../docs/core_catalog/bindings/document.lm2#L99647):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetSubject(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1046)

  Source: [pdfio.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-213) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bc819fc664b890e8).

  <a id="reading-method-capi_bc819fc664b890e8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L99652)

  **Call shape [`pdfioFileGetTitle`](../../docs/core_catalog/bindings/document.lm2#L99652):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetTitle(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1057)

  Source: [pdfio.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-214) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5a1d4e5bcf60b5e4).

  <a id="reading-method-capi_5a1d4e5bcf60b5e4"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99657)

  **Call shape [`pdfioFileGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99657):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetVersion(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1068)

  Source: [pdfio.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-215) · [LMX adapter: document.lm2:99612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99612) · [pdfio-file.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1069)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_091a2bb6edade493).

  <a id="reading-method-capi_091a2bb6edade493"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L97832)

  **Call shape [`pdfioFileOpen`](../../docs/core_catalog/bindings/document.lm2#L97832):**

  ```lm2
  document.pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
  ```

  **C implementation:** [pdfio-file.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1113)

  Source: [pdfio.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-216) · [LMX adapter: document.lm2:97819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97819) · [pdfio-file.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1118)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1c0b0a11ed43c41b).

  <a id="reading-method-capi_1c0b0a11ed43c41b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L98492)

  **Call shape [`pdfioFileSetAuthor`](../../docs/core_catalog/bindings/document.lm2#L98492):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

  Source: [pdfio.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-217) · [LMX adapter: document.lm2:98486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98486) · [pdfio-file.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_03fd6e027cc3f3d9).

  <a id="reading-method-capi_03fd6e027cc3f3d9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L98875)

  **Call shape [`pdfioFileSetCreationDate`](../../docs/core_catalog/bindings/document.lm2#L98875):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1275)

  Source: [pdfio.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-218) · [LMX adapter: document.lm2:98869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98869) · [pdfio-file.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1276)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b5e47a2de78ce8d2).

  <a id="reading-method-capi_b5e47a2de78ce8d2"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L98498)

  **Call shape [`pdfioFileSetCreator`](../../docs/core_catalog/bindings/document.lm2#L98498):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

  Source: [pdfio.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-219) · [LMX adapter: document.lm2:98486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98486) · [pdfio-file.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f9f77c374fa85ccd).

  <a id="reading-method-capi_f9f77c374fa85ccd"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L98504)

  **Call shape [`pdfioFileSetKeywords`](../../docs/core_catalog/bindings/document.lm2#L98504):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1302)

  Source: [pdfio.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-220) · [LMX adapter: document.lm2:98486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98486) · [pdfio-file.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1303)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_568f9aab629f302c).

  <a id="reading-method-capi_568f9aab629f302c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L98510)

  **Call shape [`pdfioFileSetLanguage`](../../docs/core_catalog/bindings/document.lm2#L98510):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1323)

  Source: [pdfio.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-221) · [LMX adapter: document.lm2:98486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98486) · [pdfio-file.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1324)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f3d58a5d9e760e7e).

  <a id="reading-method-capi_f3d58a5d9e760e7e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L98881)

  **Call shape [`pdfioFileSetModificationDate`](../../docs/core_catalog/bindings/document.lm2#L98881):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1336)

  Source: [pdfio.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-222) · [LMX adapter: document.lm2:98869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98869) · [pdfio-file.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1337)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e19fdbc3fba785f3).

  <a id="reading-method-capi_e19fdbc3fba785f3"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98662)

  **Call shape [`pdfioFileSetPermissions`](../../docs/core_catalog/bindings/document.lm2#L98662):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
  ```

  **C implementation:** [pdfio-file.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1358)

  Source: [pdfio.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-223) · [LMX adapter: document.lm2:98650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98650) · [pdfio-file.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1361)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c8fa7890f1fc5060).

  <a id="reading-method-capi_c8fa7890f1fc5060"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L98516)

  **Call shape [`pdfioFileSetSubject`](../../docs/core_catalog/bindings/document.lm2#L98516):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1393)

  Source: [pdfio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-224) · [LMX adapter: document.lm2:98486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98486) · [pdfio-file.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1394)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a83dc8964710e454).

  <a id="reading-method-capi_a83dc8964710e454"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L98522)

  **Call shape [`pdfioFileSetTitle`](../../docs/core_catalog/bindings/document.lm2#L98522):**

  ```lm2
  document.pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
  ```

  **C implementation:** [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

  Source: [pdfio.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-225) · [LMX adapter: document.lm2:98486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98486) · [pdfio-file.c:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e0d9dd90df18127f).

  <a id="reading-method-capi_e0d9dd90df18127f"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L99765)

  **Call shape [`pdfioObjClose`](../../docs/core_catalog/bindings/document.lm2#L99765):**

  ```lm2
  document.pdf\pdfio\pdfioObjClose(input_obj)
  ```

  **C implementation:** [pdfio-object.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-19)

  Source: [pdfio.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-227) · [LMX adapter: document.lm2:99760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99760)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_34c9ef56968a2b02).

  <a id="reading-method-capi_34c9ef56968a2b02"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L98756)

  **Call shape [`pdfioObjCopy`](../../docs/core_catalog/bindings/document.lm2#L98756):**

  ```lm2
  document.pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
  ```

  **C implementation:** [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

  Source: [pdfio.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-228) · [LMX adapter: document.lm2:98749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98749) · [pdfio-object.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e7def77c0216898d).

  <a id="reading-method-capi_e7def77c0216898d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L98919)

  **Call shape [`pdfioObjCreateStream`](../../docs/core_catalog/bindings/document.lm2#L98919):**

  ```lm2
  document.pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
  ```

  **C implementation:** [pdfio-object.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-158)

  Source: [pdfio.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-229) · [LMX adapter: document.lm2:98912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98912) · [pdfio-object.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7a06f2cece8653a8).

  <a id="reading-method-capi_7a06f2cece8653a8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L99774)

  **Call shape [`pdfioObjGetArray`](../../docs/core_catalog/bindings/document.lm2#L99774):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetArray(input_obj)
  ```

  **C implementation:** [pdfio-object.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-252)

  Source: [pdfio.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-230) · [LMX adapter: document.lm2:99769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99769)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b1d8f3725e17f6ff).

  <a id="reading-method-capi_b1d8f3725e17f6ff"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L99783)

  **Call shape [`pdfioObjGetDict`](../../docs/core_catalog/bindings/document.lm2#L99783):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetDict(input_obj)
  ```

  **C implementation:** [pdfio-object.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-272)

  Source: [pdfio.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-231) · [LMX adapter: document.lm2:99778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99778)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_58d42c4a492e5772).

  <a id="reading-method-capi_58d42c4a492e5772"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L99812)

  **Call shape [`pdfioObjGetGeneration`](../../docs/core_catalog/bindings/document.lm2#L99812):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetGeneration(input_obj)
  ```

  **C implementation:** [pdfio-object.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-303)

  Source: [pdfio.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-232) · [LMX adapter: document.lm2:99807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99807)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0181f98d2d295c21).

  <a id="reading-method-capi_0181f98d2d295c21"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L99798)

  **Call shape [`pdfioObjGetLength`](../../docs/core_catalog/bindings/document.lm2#L99798):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetLength(input_obj)
  ```

  <a id="worked-capi_b90ea813a21b7f01"></a>
  **LMX example · `pdfioObjGetLength`**

  Compare the result of `pdfioObjGetLength` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.pdf\pdfio\pdfioObjGetLength(obj)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pdfio-object.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-314)

  Source: [pdfio.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-233) · [LMX adapter: document.lm2:99787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99787)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b90ea813a21b7f01).

  <a id="reading-method-capi_b90ea813a21b7f01"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L99732)

  **Call shape [`pdfioObjGetName`](../../docs/core_catalog/bindings/document.lm2#L99732):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetName(input_obj)
  ```

  **C implementation:** [pdfio-object.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-359)

  Source: [pdfio.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-234) · [LMX adapter: document.lm2:99727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99727)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_53ab49c41b1c5ba9).

  <a id="reading-method-capi_53ab49c41b1c5ba9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L99803)

  **Call shape [`pdfioObjGetNumber`](../../docs/core_catalog/bindings/document.lm2#L99803):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetNumber(input_obj)
  ```

  **C implementation:** [pdfio-object.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-379)

  Source: [pdfio.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-235) · [LMX adapter: document.lm2:99787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99787)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6656f1208ec031d1).

  <a id="reading-method-capi_6656f1208ec031d1"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L99737)

  **Call shape [`pdfioObjGetSubtype`](../../docs/core_catalog/bindings/document.lm2#L99737):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetSubtype(input_obj)
  ```

  **C implementation:** [pdfio-object.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-403)

  Source: [pdfio.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-236) · [LMX adapter: document.lm2:99727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99727)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_347c30898d7522d0).

  <a id="reading-method-capi_347c30898d7522d0"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L99742)

  **Call shape [`pdfioObjGetType`](../../docs/core_catalog/bindings/document.lm2#L99742):**

  ```lm2
  document.pdf\pdfio\pdfioObjGetType(input_obj)
  ```

  **C implementation:** [pdfio-object.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-433)

  Source: [pdfio.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-237) · [LMX adapter: document.lm2:99727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99727)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_407e8f1f96cca2c1).

  <a id="reading-method-capi_407e8f1f96cca2c1"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98907)

  **Call shape [`pdfioObjOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98907):**

  ```lm2
  document.pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
  ```

  **C implementation:** [pdfio-object.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-562)

  Source: [pdfio.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-238) · [LMX adapter: document.lm2:98900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98900) · [pdfio-object.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-563)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c66df76a41024d38).

  <a id="reading-method-capi_c66df76a41024d38"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

### PDF dictionaries and arrays

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `a`, `pdf` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `key`, `value`, `n`, `valuelen`, `length`, `cb`, `cb_data` | A dictionary key or array index, assigned value and its length. During dictionary iteration, a callback receives keys along with cb_data. |

- [`document.pdf\pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L99597)

  Functions...

  **Call shape [`pdfioArrayAppendArray`](../../docs/core_catalog/bindings/document.lm2#L99597):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-25)

  Source: [pdfio.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-128) · [LMX adapter: document.lm2:99590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99590) · [pdfio.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-132) · [LMX adapter: document.lm2:99590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99590)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1b3155b96ef3418e).

  <a id="reading-method-capi_1b3155b96ef3418e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L97940)

  **Call shape [`pdfioArrayAppendBinary`](../../docs/core_catalog/bindings/document.lm2#L97940):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
  ```

  **C implementation:** [pdfio-array.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-49)

  Source: [pdfio.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-133) · [LMX adapter: document.lm2:97931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97931) · [pdfio-array.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-50)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a3a65ca1df58d5a9).

  <a id="reading-method-capi_a3a65ca1df58d5a9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L97964)

  **Call shape [`pdfioArrayAppendBoolean`](../../docs/core_catalog/bindings/document.lm2#L97964):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-87)

  Source: [pdfio.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-134) · [LMX adapter: document.lm2:97957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97957) · [pdfio-array.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f12ec090c48c204c).

  <a id="reading-method-capi_f12ec090c48c204c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L98115)

  **Call shape [`pdfioArrayAppendDate`](../../docs/core_catalog/bindings/document.lm2#L98115):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-111)

  Source: [pdfio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-135) · [LMX adapter: document.lm2:98108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98108) · [pdfio-array.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-112)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_49584214d88253d8).

  <a id="reading-method-capi_49584214d88253d8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L97976)

  **Call shape [`pdfioArrayAppendDict`](../../docs/core_catalog/bindings/document.lm2#L97976):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-135)

  Source: [pdfio.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-136) · [LMX adapter: document.lm2:97969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97969) · [pdfio-array.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e09a975179ac17a8).

  <a id="reading-method-capi_e09a975179ac17a8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L97920)

  **Call shape [`pdfioArrayAppendName`](../../docs/core_catalog/bindings/document.lm2#L97920):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendName(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-159)

  Source: [pdfio.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-137) · [LMX adapter: document.lm2:97913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97913) · [pdfio-array.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_13175d3256cdc4bb).

  <a id="reading-method-capi_13175d3256cdc4bb"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L97952)

  **Call shape [`pdfioArrayAppendNumber`](../../docs/core_catalog/bindings/document.lm2#L97952):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-183)

  Source: [pdfio.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-138) · [LMX adapter: document.lm2:97945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97945) · [pdfio-array.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e52d5a6fcb4db201).

  <a id="reading-method-capi_e52d5a6fcb4db201"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L97988)

  **Call shape [`pdfioArrayAppendObj`](../../docs/core_catalog/bindings/document.lm2#L97988):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-207)

  Source: [pdfio.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-139) · [LMX adapter: document.lm2:97981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97981) · [pdfio-array.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-208)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0659fad67cedef73).

  <a id="reading-method-capi_0659fad67cedef73"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L98674)

  **Call shape [`pdfioArrayCopy`](../../docs/core_catalog/bindings/document.lm2#L98674):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
  ```

  **C implementation:** [pdfio-array.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-256)

  Source: [pdfio.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-141) · [LMX adapter: document.lm2:98667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98667) · [pdfio-array.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-257)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9b6df76da86683ba).

  <a id="reading-method-capi_9b6df76da86683ba"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L99675)

  **Call shape [`pdfioArrayCreate`](../../docs/core_catalog/bindings/document.lm2#L99675):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreate(input_pdf)
  ```

  **C implementation:** [pdfio-array.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-301)

  Source: [pdfio.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-142) · [LMX adapter: document.lm2:99670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99670)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0a9d87dfcc2ecb2b).

  <a id="reading-method-capi_0a9d87dfcc2ecb2b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L98000)

  **Call shape [`pdfioArrayGetArray`](../../docs/core_catalog/bindings/document.lm2#L98000):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetArray(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

  Source: [pdfio.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-143) · [LMX adapter: document.lm2:97993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97993) · [pdfio-array.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ed3b6f95970ba498).

  <a id="reading-method-capi_ed3b6f95970ba498"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98103)

  **Call shape [`pdfioArrayGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98103):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
  ```

  **C implementation:** [pdfio-array.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-421)

  Source: [pdfio.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-144) · [LMX adapter: document.lm2:98094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98094) · [pdfio-array.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-422)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d4c001a8b27eb874).

  <a id="reading-method-capi_d4c001a8b27eb874"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98039)

  **Call shape [`pdfioArrayGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98039):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

  Source: [pdfio.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-145) · [LMX adapter: document.lm2:98032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98032) · [pdfio-array.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_855bfcc9408afd67).

  <a id="reading-method-capi_855bfcc9408afd67"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L98089)

  **Call shape [`pdfioArrayGetDate`](../../docs/core_catalog/bindings/document.lm2#L98089):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetDate(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

  Source: [pdfio.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-146) · [LMX adapter: document.lm2:98082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98082) · [pdfio-array.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ba3175cdd74c1cd2).

  <a id="reading-method-capi_ba3175cdd74c1cd2"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L98067)

  **Call shape [`pdfioArrayGetDict`](../../docs/core_catalog/bindings/document.lm2#L98067):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetDict(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

  Source: [pdfio.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-147) · [LMX adapter: document.lm2:98060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98060) · [pdfio-array.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0013afe182a653e5).

  <a id="reading-method-capi_0013afe182a653e5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L98011)

  **Call shape [`pdfioArrayGetName`](../../docs/core_catalog/bindings/document.lm2#L98011):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetName(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

  Source: [pdfio.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-148) · [LMX adapter: document.lm2:98004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98004) · [pdfio-array.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b42190da4c35685d).

  <a id="reading-method-capi_b42190da4c35685d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98028)

  **Call shape [`pdfioArrayGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98028):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

  Source: [pdfio.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-149) · [LMX adapter: document.lm2:98021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98021) · [pdfio-array.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_644109ee9227e8f5).

  <a id="reading-method-capi_644109ee9227e8f5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L98078)

  **Call shape [`pdfioArrayGetObj`](../../docs/core_catalog/bindings/document.lm2#L98078):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetObj(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

  Source: [pdfio.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-150) · [LMX adapter: document.lm2:98071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98071) · [pdfio-array.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5a377cfc177162a5).

  <a id="reading-method-capi_5a377cfc177162a5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L98056)

  **Call shape [`pdfioArrayGetType`](../../docs/core_catalog/bindings/document.lm2#L98056):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetType(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

  Source: [pdfio.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-153) · [LMX adapter: document.lm2:98049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98049) · [pdfio-array.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1a762650a2955b6b).

  <a id="reading-method-capi_1a762650a2955b6b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L98045)

  **Call shape [`pdfioArrayRemove`](../../docs/core_catalog/bindings/document.lm2#L98045):**

  ```lm2
  document.pdf\pdfio\pdfioArrayRemove(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

  Source: [pdfio.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-154) · [LMX adapter: document.lm2:98032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98032) · [pdfio-array.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8d8fa98a07dbc8d8).

  <a id="reading-method-capi_8d8fa98a07dbc8d8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L98166)

  **Call shape [`pdfioDictClear`](../../docs/core_catalog/bindings/document.lm2#L98166):**

  ```lm2
  document.pdf\pdfio\pdfioDictClear(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

  Source: [pdfio.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-156) · [LMX adapter: document.lm2:98159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98159) · [pdfio-dict.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dcea4bff082ebb68).

  <a id="reading-method-capi_dcea4bff082ebb68"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L98697)

  **Call shape [`pdfioDictCopy`](../../docs/core_catalog/bindings/document.lm2#L98697):**

  ```lm2
  document.pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
  ```

  **C implementation:** [pdfio-dict.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-71)

  Source: [pdfio.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-157) · [LMX adapter: document.lm2:98690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98690) · [pdfio-dict.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_28f401304fa125cf).

  <a id="reading-method-capi_28f401304fa125cf"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L99689)

  **Call shape [`pdfioDictCreate`](../../docs/core_catalog/bindings/document.lm2#L99689):**

  ```lm2
  document.pdf\pdfio\pdfioDictCreate(input_pdf)
  ```

  **C implementation:** [pdfio-dict.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-157)

  Source: [pdfio.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-158) · [LMX adapter: document.lm2:99684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99684)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e5966116ce8840a5).

  <a id="reading-method-capi_e5966116ce8840a5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L98200)

  **Call shape [`pdfioDictGetArray`](../../docs/core_catalog/bindings/document.lm2#L98200):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetArray(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

  Source: [pdfio.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-159) · [LMX adapter: document.lm2:98193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98193) · [pdfio-dict.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5311a9a5e732262c).

  <a id="reading-method-capi_5311a9a5e732262c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98403)

  **Call shape [`pdfioDictGetBinary`](../../docs/core_catalog/bindings/document.lm2#L98403):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
  ```

  **C implementation:** [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

  Source: [pdfio.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-160) · [LMX adapter: document.lm2:98394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98394) · [pdfio-dict.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ff0235f42d6affb6).

  <a id="reading-method-capi_ff0235f42d6affb6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98172)

  **Call shape [`pdfioDictGetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98172):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

  Source: [pdfio.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-161) · [LMX adapter: document.lm2:98159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98159) · [pdfio-dict.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9e68e57ff023da41).

  <a id="reading-method-capi_9e68e57ff023da41"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L98222)

  **Call shape [`pdfioDictGetDate`](../../docs/core_catalog/bindings/document.lm2#L98222):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetDate(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

  Source: [pdfio.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-162) · [LMX adapter: document.lm2:98215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98215) · [pdfio-dict.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a413c6aa81077318).

  <a id="reading-method-capi_a413c6aa81077318"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L98127)

  **Call shape [`pdfioDictGetDict`](../../docs/core_catalog/bindings/document.lm2#L98127):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetDict(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

  Source: [pdfio.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-163) · [LMX adapter: document.lm2:98120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98120) · [pdfio-dict.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2e2523a00a02bf11).

  <a id="reading-method-capi_2e2523a00a02bf11"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L98442)

  **Call shape [`pdfioDictGetKey`](../../docs/core_catalog/bindings/document.lm2#L98442):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetKey(input_dict input_n)
  ```

  **C implementation:** [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

  Source: [pdfio.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-164) · [LMX adapter: document.lm2:98435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98435) · [pdfio-dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7f28308c4830d8da).

  <a id="reading-method-capi_7f28308c4830d8da"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L98138)

  **Call shape [`pdfioDictGetName`](../../docs/core_catalog/bindings/document.lm2#L98138):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetName(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

  Source: [pdfio.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-165) · [LMX adapter: document.lm2:98131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98131) · [pdfio-dict.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_33a23cff58521e3b).

  <a id="reading-method-capi_33a23cff58521e3b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L99607)

  **Call shape [`pdfioDictGetNumPairs`](../../docs/core_catalog/bindings/document.lm2#L99607):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetNumPairs(input_dict)
  ```

  <a id="worked-capi_2a874837a6573db7"></a>
  **LMX example · `pdfioDictGetNumPairs`**

  Compare the result of `pdfioDictGetNumPairs` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.pdf\pdfio\pdfioDictGetNumPairs(dict)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pdfio-dict.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-427)

  Source: [pdfio.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-166) · [LMX adapter: document.lm2:99602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99602)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a874837a6573db7).

  <a id="reading-method-capi_2a874837a6573db7"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98155)

  **Call shape [`pdfioDictGetNumber`](../../docs/core_catalog/bindings/document.lm2#L98155):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

  Source: [pdfio.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-167) · [LMX adapter: document.lm2:98148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98148) · [pdfio-dict.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e689e203ad953e3d).

  <a id="reading-method-capi_e689e203ad953e3d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L98211)

  **Call shape [`pdfioDictGetObj`](../../docs/core_catalog/bindings/document.lm2#L98211):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetObj(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

  Source: [pdfio.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-168) · [LMX adapter: document.lm2:98204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98204) · [pdfio-dict.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8d1da5fc2af4030c).

  <a id="reading-method-capi_8d1da5fc2af4030c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L98189)

  **Call shape [`pdfioDictGetType`](../../docs/core_catalog/bindings/document.lm2#L98189):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetType(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

  Source: [pdfio.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-171) · [LMX adapter: document.lm2:98182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98182) · [pdfio-dict.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9495b9dd0e11908c).

  <a id="reading-method-capi_9495b9dd0e11908c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L98430)

  **Call shape [`pdfioDictIterateKeys`](../../docs/core_catalog/bindings/document.lm2#L98430):**

  ```lm2
  document.pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
  ```

  **C implementation:** [pdfio-dict.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-651)

  Source: [pdfio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-172) · [LMX adapter: document.lm2:98422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98422) · [pdfio-dict.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-653)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a4de7bb3787b64e7).

  <a id="reading-method-capi_a4de7bb3787b64e7"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L98300)

  **Call shape [`pdfioDictSetArray`](../../docs/core_catalog/bindings/document.lm2#L98300):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

  Source: [pdfio.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-173) · [LMX adapter: document.lm2:98291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98291) · [pdfio-dict.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_de0f585b6029b62d).

  <a id="reading-method-capi_de0f585b6029b62d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L98258)

  **Call shape [`pdfioDictSetBinary`](../../docs/core_catalog/bindings/document.lm2#L98258):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
  ```

  **C implementation:** [pdfio-dict.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-769)

  Source: [pdfio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-174) · [LMX adapter: document.lm2:98247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98247) · [pdfio-dict.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-770)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_abd578f3f8cadc6d).

  <a id="reading-method-capi_abd578f3f8cadc6d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98286)

  **Call shape [`pdfioDictSetBoolean`](../../docs/core_catalog/bindings/document.lm2#L98286):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

  Source: [pdfio.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-175) · [LMX adapter: document.lm2:98277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98277) · [pdfio-dict.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_75c769e441c49f6c).

  <a id="reading-method-capi_75c769e441c49f6c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L98417)

  **Call shape [`pdfioDictSetDate`](../../docs/core_catalog/bindings/document.lm2#L98417):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

  Source: [pdfio.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-176) · [LMX adapter: document.lm2:98408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98408) · [pdfio-dict.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e794d9a2ffe9cea6).

  <a id="reading-method-capi_e794d9a2ffe9cea6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L98328)

  **Call shape [`pdfioDictSetDict`](../../docs/core_catalog/bindings/document.lm2#L98328):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

  Source: [pdfio.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-177) · [LMX adapter: document.lm2:98319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98319) · [pdfio-dict.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_dc5e5c51091c2976).

  <a id="reading-method-capi_dc5e5c51091c2976"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L98235)

  **Call shape [`pdfioDictSetName`](../../docs/core_catalog/bindings/document.lm2#L98235):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

  Source: [pdfio.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-178) · [LMX adapter: document.lm2:98227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98227) · [pdfio-dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d6c7b222bb8f3fab).

  <a id="reading-method-capi_d6c7b222bb8f3fab"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L98178)

  **Call shape [`pdfioDictSetNull`](../../docs/core_catalog/bindings/document.lm2#L98178):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetNull(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

  Source: [pdfio.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-179) · [LMX adapter: document.lm2:98159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98159) · [pdfio-dict.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_33fedf66778837c9).

  <a id="reading-method-capi_33fedf66778837c9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L98272)

  **Call shape [`pdfioDictSetNumber`](../../docs/core_catalog/bindings/document.lm2#L98272):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

  Source: [pdfio.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-180) · [LMX adapter: document.lm2:98263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98263) · [pdfio-dict.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a592f32ef6534d33).

  <a id="reading-method-capi_a592f32ef6534d33"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L98342)

  **Call shape [`pdfioDictSetObj`](../../docs/core_catalog/bindings/document.lm2#L98342):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

  Source: [pdfio.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-181) · [LMX adapter: document.lm2:98333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98333) · [pdfio-dict.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_cebb6605eb8c13ba).

  <a id="reading-method-capi_cebb6605eb8c13ba"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

### Content streams

| Arguments | Meaning and use |
| --- | --- |
| `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `buffer`, `bytes`, `bufsize`, `s`, `format`, `varargs` | Read/write bytes and length, or an output string/format. The stream retains its position between successive calls. |

- [`document.pdf\pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L99881)

  **Call shape [`pdfioStreamClose`](../../docs/core_catalog/bindings/document.lm2#L99881):**

  ```lm2
  document.pdf\pdfio\pdfioStreamClose(input_st)
  ```

  <a id="worked-capi_b25329a67df41f71"></a>
  **LMX example · `pdfioStreamClose`**

  Record the answer from `pdfioStreamClose` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool document.pdf\pdfio\pdfioStreamClose(st)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pdfio-stream.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-28)

  Source: [pdfio.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-244) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b25329a67df41f71).

  <a id="reading-method-capi_b25329a67df41f71"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L99524)

  **Call shape [`pdfioStreamConsume`](../../docs/core_catalog/bindings/document.lm2#L99524):**

  ```lm2
  document.pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-347)

  Source: [pdfio.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-245) · [LMX adapter: document.lm2:99517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99517) · [pdfio-stream.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-348)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_73b1d76620870f54).

  <a id="reading-method-capi_73b1d76620870f54"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L99512)

  **Call shape [`pdfioStreamGetToken`](../../docs/core_catalog/bindings/document.lm2#L99512):**

  ```lm2
  document.pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
  ```

  **C implementation:** [pdfio-stream.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-395)

  Source: [pdfio.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-246) · [LMX adapter: document.lm2:99503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99503) · [pdfio-stream.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-397)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a2721e1c2d10c5d6).

  <a id="reading-method-capi_a2721e1c2d10c5d6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L99491)

  **Call shape [`pdfioStreamPeek`](../../docs/core_catalog/bindings/document.lm2#L99491):**

  ```lm2
  document.pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-661)

  Source: [pdfio.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-247) · [LMX adapter: document.lm2:99482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99482) · [pdfio-stream.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-662)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f1b50d6a0e77034a).

  <a id="reading-method-capi_f1b50d6a0e77034a"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamPrintf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e)

  **Call form `pdfioStreamPrintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-stream.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-712)

  Source: [pdfio.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-248) · [LMX description: pdf_extra_pdfio.lmx:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-242) · [pdfio-stream.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-714)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe9c9099165e144e).

  <a id="reading-method-capi_fe9c9099165e144e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L98962)

  **Call shape [`pdfioStreamPuts`](../../docs/core_catalog/bindings/document.lm2#L98962):**

  ```lm2
  document.pdf\pdfio\pdfioStreamPuts(input_st input_s)
  ```

  **C implementation:** [pdfio-stream.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-760)

  Source: [pdfio.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-250) · [LMX adapter: document.lm2:98955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98955) · [pdfio-stream.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-761)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_be635a34b8fe5100).

  <a id="reading-method-capi_be635a34b8fe5100"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L99498)

  **Call shape [`pdfioStreamRead`](../../docs/core_catalog/bindings/document.lm2#L99498):**

  ```lm2
  document.pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-780)

  Source: [pdfio.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-251) · [LMX adapter: document.lm2:99482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99482) · [pdfio-stream.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-782)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_37f9b05a7022d43a).

  <a id="reading-method-capi_37f9b05a7022d43a"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L99022)

  **Call shape [`pdfioStreamWrite`](../../docs/core_catalog/bindings/document.lm2#L99022):**

  ```lm2
  document.pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
  ```

  **C implementation:** [pdfio-stream.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-846)

  Source: [pdfio.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-252) · [LMX adapter: document.lm2:99013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99013) · [pdfio-stream.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-848)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b62dbe94266a35d7).

  <a id="reading-method-capi_b62dbe94266a35d7"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

### Geometry and content state

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `x`, `y`, `x1`, `y1`, `x2`, `y2`, `tx` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `fill_colour`, `border_width`, `xradius`, `yradius`, `m`, `sx`, `sy` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |

- [`document.pdf\pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97393)

  Add a cubic bezier curve to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_cubic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97393):**

  ```lm2
  document.pdf\pdfgen\pdf_add_cubic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_xq2 input_yq2 input_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1805)

  Source: [pdfgen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-335) · [LMX adapter: document.lm2:97372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97372) · [pdfgen.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-351) · [LMX adapter: document.lm2:97372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97372)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_1a17667a1f85af20).

  <a id="reading-method-capi_1a17667a1f85af20"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L97439)

  Add an ellipse to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_ellipse`](../../docs/core_catalog/bindings/document.lm2#L97439):**

  ```lm2
  document.pdf\pdfgen\pdf_add_ellipse(input_pdf input_page input_x input_y input_xradius input_yradius input_width input_colour input_fill_colour)
  ```

  **C implementation:** [pdfgen.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1899)

  Source: [pdfgen.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-391) · [LMX adapter: document.lm2:97421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97421) · [pdfgen.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-404) · [LMX adapter: document.lm2:97421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97421)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_f413221b3703a0f5).

  <a id="reading-method-capi_f413221b3703a0f5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L97350)

  Add an outline polygon to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_polygon`](../../docs/core_catalog/bindings/document.lm2#L97350):**

  ```lm2
  document.pdf\pdfgen\pdf_add_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1992)

  Source: [pdfgen.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-456) · [LMX adapter: document.lm2:97319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97319) · [pdfgen.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-467) · [LMX adapter: document.lm2:97319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97319)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_989a3135dd634eb5).

  <a id="reading-method-capi_989a3135dd634eb5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97463)

  Add a quadratic bezier curve to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_quadratic_bezier`](../../docs/core_catalog/bindings/document.lm2#L97463):**

  ```lm2
  document.pdf\pdfgen\pdf_add_quadratic_bezier(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_xq1 input_yq1 input_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1827)

  Source: [pdfgen.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-356) · [LMX adapter: document.lm2:97444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97444) · [pdfgen.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-370) · [LMX adapter: document.lm2:97444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97444)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_7c342e1cfffe64f3).

  <a id="reading-method-capi_7c342e1cfffe64f3"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L99008)

  PDF content drawing functions...

  **Call shape [`pdfioContentBeginMarked`](../../docs/core_catalog/bindings/document.lm2#L99008):**

  ```lm2
  document.pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
  ```

  **C implementation:** [pdfio-content.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-484)

  Source: [pdfio-content.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-71) · [LMX adapter: document.lm2:98998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98998) · [pdfio-content.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-72) · [LMX adapter: document.lm2:98998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98998)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe05d65dab9bdebe).

  <a id="reading-method-capi_fe05d65dab9bdebe"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L99831)

  **Call shape [`pdfioContentEndMarked`](../../docs/core_catalog/bindings/document.lm2#L99831):**

  ```lm2
  document.pdf\pdfio\pdfioContentEndMarked(input_st)
  ```

  **C implementation:** [pdfio-content.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-567)

  Source: [pdfio-content.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-75) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826) · [pdfio-content.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-568)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2931cb3a9b38fa9b).

  <a id="reading-method-capi_2931cb3a9b38fa9b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L99459)

  **Call shape [`pdfioContentMatrixConcat`](../../docs/core_catalog/bindings/document.lm2#L99459):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
  ```

  **C implementation:** [pdfio-content.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-606)

  Source: [pdfio-content.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-78) · [LMX adapter: document.lm2:99452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99452) · [pdfio-content.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-608)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e76f9d4d5575d852).

  <a id="reading-method-capi_e76f9d4d5575d852"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L99159)

  **Call shape [`pdfioContentMatrixScale`](../../docs/core_catalog/bindings/document.lm2#L99159):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
  ```

  **C implementation:** [pdfio-content.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-638)

  Source: [pdfio-content.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-80) · [LMX adapter: document.lm2:99151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99151) · [pdfio-content.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-639)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a35cc59cd2011c96).

  <a id="reading-method-capi_a35cc59cd2011c96"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L99171)

  **Call shape [`pdfioContentMatrixTranslate`](../../docs/core_catalog/bindings/document.lm2#L99171):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
  ```

  **C implementation:** [pdfio-content.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-652)

  Source: [pdfio-content.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-81) · [LMX adapter: document.lm2:99163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99163) · [pdfio-content.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-653)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f3e2895601f52d91).

  <a id="reading-method-capi_f3e2895601f52d91"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L99846)

  **Call shape [`pdfioContentRestore`](../../docs/core_catalog/bindings/document.lm2#L99846):**

  ```lm2
  document.pdf\pdfio\pdfioContentRestore(input_st)
  ```

  **C implementation:** [pdfio-content.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-785)

  Source: [pdfio-content.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-90) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826) · [pdfio-content.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-786)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b98461d5b6852b6d).

  <a id="reading-method-capi_b98461d5b6852b6d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L99851)

  **Call shape [`pdfioContentSave`](../../docs/core_catalog/bindings/document.lm2#L99851):**

  ```lm2
  document.pdf\pdfio\pdfioContentSave(input_st)
  ```

  <a id="worked-capi_4f83d7353c43eb0f"></a>
  **LMX example · `pdfioContentSave`**

  Record the answer from `pdfioContentSave` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool document.pdf\pdfio\pdfioContentSave(st)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pdfio-content.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-797)

  Source: [pdfio-content.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-91) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_4f83d7353c43eb0f).

  <a id="reading-method-capi_4f83d7353c43eb0f"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L99045)

  **Call shape [`pdfioContentSetFlatness`](../../docs/core_catalog/bindings/document.lm2#L99045):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
  ```

  **C implementation:** [pdfio-content.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-916)

  Source: [pdfio-content.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-99) · [LMX adapter: document.lm2:99038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99038) · [pdfio-content.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-918)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_717bc506cd33f850).

  <a id="reading-method-capi_717bc506cd33f850"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L99096)

  **Call shape [`pdfioContentSetMiterLimit`](../../docs/core_catalog/bindings/document.lm2#L99096):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
  ```

  **C implementation:** [pdfio-content.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-968)

  Source: [pdfio-content.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-103) · [LMX adapter: document.lm2:99089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99089) · [pdfio-content.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-970)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6dbd35187854ac98).

  <a id="reading-method-capi_6dbd35187854ac98"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

### Fonts and supporting data

| Arguments | Meaning and use |
| --- | --- |
| `font` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `err_cb`, `err_data`, `filename`, `data`, `data_size` | A file/byte contents and I/O, error/password callbacks. User state accompanies each callback. |
| `font`, `s`, `size` | Font, text, size and layout settings. Wrap_width bounds line wrapping, align selects alignment, and text_width receives measured width. |

- [`document.pdf\ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L97849)

  Functions...

  **Call shape [`ttfCreate`](../../docs/core_catalog/bindings/document.lm2#L97849):**

  ```lm2
  document.pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
  ```

  **C implementation:** [ttf.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-342)

  Source: [ttf.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-79) · [LMX adapter: document.lm2:97837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97837) · [ttf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-83) · [LMX adapter: document.lm2:97837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97837)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7cc0b7c7aa248637).

  <a id="reading-method-capi_7cc0b7c7aa248637"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L97866)

  **Call shape [`ttfCreateData`](../../docs/core_catalog/bindings/document.lm2#L97866):**

  ```lm2
  document.pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
  ```

  **C implementation:** [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

  Source: [ttf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-84) · [LMX adapter: document.lm2:97854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97854) · [ttf.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ca483cd1b5c50341).

  <a id="reading-method-capi_ca483cd1b5c50341"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L100002)

  **Call shape [`ttfDelete`](../../docs/core_catalog/bindings/document.lm2#L100002):**

  ```lm2
  document.pdf\pdfio\ttfDelete(input_font)
  ```

  **C implementation:** [ttf.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-415)

  Source: [ttf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-85) · [LMX adapter: document.lm2:99998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99998)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ebe7fc22008a296f).

  <a id="reading-method-capi_ebe7fc22008a296f"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L99924)

  **Call shape [`ttfGetAscent`](../../docs/core_catalog/bindings/document.lm2#L99924):**

  ```lm2
  document.pdf\pdfio\ttfGetAscent(input_font)
  ```

  **C implementation:** [ttf.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-452)

  Source: [ttf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-86) · [LMX adapter: document.lm2:99919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99919)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_507901e4d377d1b0).

  <a id="reading-method-capi_507901e4d377d1b0"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L99576)

  **Call shape [`ttfGetBounds`](../../docs/core_catalog/bindings/document.lm2#L99576):**

  ```lm2
  document.pdf\pdfio\ttfGetBounds(input_font input_bounds)
  ```

  **C implementation:** [ttf.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-467)

  Source: [ttf.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-87) · [LMX adapter: document.lm2:99569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99569) · [ttf.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-468)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3a08f36611769fa8).

  <a id="reading-method-capi_3a08f36611769fa8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L99564)

  **Call shape [`ttfGetCMap`](../../docs/core_catalog/bindings/document.lm2#L99564):**

  ```lm2
  document.pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
  ```

  **C implementation:** [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

  Source: [ttf.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-88) · [LMX adapter: document.lm2:99557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99557) · [ttf.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_76b2cc8cc8b4439f).

  <a id="reading-method-capi_76b2cc8cc8b4439f"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L99891)

  **Call shape [`ttfGetCopyright`](../../docs/core_catalog/bindings/document.lm2#L99891):**

  ```lm2
  document.pdf\pdfio\ttfGetCopyright(input_font)
  ```

  **C implementation:** [ttf.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-526)

  Source: [ttf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-90) · [LMX adapter: document.lm2:99886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99886)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_913a7cbf7661a70c).

  <a id="reading-method-capi_913a7cbf7661a70c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L99934)

  **Call shape [`ttfGetDescent`](../../docs/core_catalog/bindings/document.lm2#L99934):**

  ```lm2
  document.pdf\pdfio\ttfGetDescent(input_font)
  ```

  **C implementation:** [ttf.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-537)

  Source: [ttf.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-91) · [LMX adapter: document.lm2:99919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99919)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ea56518d38e0bb4c).

  <a id="reading-method-capi_ea56518d38e0bb4c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L99540)

  **Call shape [`ttfGetExtents`](../../docs/core_catalog/bindings/document.lm2#L99540):**

  ```lm2
  document.pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
  ```

  **C implementation:** [ttf.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-554)

  Source: [ttf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-92) · [LMX adapter: document.lm2:99529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99529) · [ttf.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-558)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_486997861e5fab56).

  <a id="reading-method-capi_486997861e5fab56"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L99896)

  **Call shape [`ttfGetFamily`](../../docs/core_catalog/bindings/document.lm2#L99896):**

  ```lm2
  document.pdf\pdfio\ttfGetFamily(input_font)
  ```

  **C implementation:** [ttf.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-650)

  Source: [ttf.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-93) · [LMX adapter: document.lm2:99886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99886)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_757474180b249c6d).

  <a id="reading-method-capi_757474180b249c6d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L99915)

  **Call shape [`ttfGetItalicAngle`](../../docs/core_catalog/bindings/document.lm2#L99915):**

  ```lm2
  document.pdf\pdfio\ttfGetItalicAngle(input_font)
  ```

  **C implementation:** [ttf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-661)

  Source: [ttf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-94) · [LMX adapter: document.lm2:99910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99910)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_67c414ed3a794da3).

  <a id="reading-method-capi_67c414ed3a794da3"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L99901)

  **Call shape [`ttfGetPostScriptName`](../../docs/core_catalog/bindings/document.lm2#L99901):**

  ```lm2
  document.pdf\pdfio\ttfGetPostScriptName(input_font)
  ```

  **C implementation:** [ttf.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-705)

  Source: [ttf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-98) · [LMX adapter: document.lm2:99886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99886) · [ttf.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-706)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0fc0d18ddc682644).

  <a id="reading-method-capi_0fc0d18ddc682644"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L99976)

  **Call shape [`ttfGetStretch`](../../docs/core_catalog/bindings/document.lm2#L99976):**

  ```lm2
  document.pdf\pdfio\ttfGetStretch(input_font)
  ```

  **C implementation:** [ttf.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-717)

  Source: [ttf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-99) · [LMX adapter: document.lm2:99971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99971)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5e93d65b5c61f2d6).

  <a id="reading-method-capi_5e93d65b5c61f2d6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L99985)

  **Call shape [`ttfGetStyle`](../../docs/core_catalog/bindings/document.lm2#L99985):**

  ```lm2
  document.pdf\pdfio\ttfGetStyle(input_font)
  ```

  **C implementation:** [ttf.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-728)

  Source: [ttf.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-100) · [LMX adapter: document.lm2:99980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99980)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_59d3d98e69266d4c).

  <a id="reading-method-capi_59d3d98e69266d4c"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99906)

  **Call shape [`ttfGetVersion`](../../docs/core_catalog/bindings/document.lm2#L99906):**

  ```lm2
  document.pdf\pdfio\ttfGetVersion(input_font)
  ```

  <a id="worked-capi_fe09e61d9d12d481"></a>
  **LMX example · `ttfGetVersion`**

  Save the address returned by `ttfGetVersion` and check it before accessing the data.

  ```lm2
  const: address :@char document.pdf\pdfio\ttfGetVersion(font)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ttf.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-739)

  Source: [ttf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-101) · [LMX adapter: document.lm2:99886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99886)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe09e61d9d12d481).

  <a id="reading-method-capi_fe09e61d9d12d481"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L99994)

  **Call shape [`ttfGetWeight`](../../docs/core_catalog/bindings/document.lm2#L99994):**

  ```lm2
  document.pdf\pdfio\ttfGetWeight(input_font)
  ```

  **C implementation:** [ttf.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-750)

  Source: [ttf.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-103) · [LMX adapter: document.lm2:99989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99989)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_58213007a1871420).

  <a id="reading-method-capi_58213007a1871420"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L99958)

  **Call shape [`ttfIsFixedPitch`](../../docs/core_catalog/bindings/document.lm2#L99958):**

  ```lm2
  document.pdf\pdfio\ttfIsFixedPitch(input_font)
  ```

  **C implementation:** [ttf.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-796)

  Source: [ttf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-105) · [LMX adapter: document.lm2:99953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99953)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_977f09f213b685a7).

  <a id="reading-method-capi_977f09f213b685a7"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

<a id="purpose-pages"></a>
## Pages and sizes

Create a page with dimensions and content, then add it to the document. Page number, width and height describe the page; PDF-array size counts elements in a separate object.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page`, `font`, `dict`, `a`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `n`, `srcpage`, `dict`, `degrees`, `decode`, `ch` | Page number/source page, parameter dictionary and rotation angle. Decode selects decoding of an opened page stream; ch is used for character width. |

- [`document.pdf\pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L97685)

  Add a new page to the given pdf

  **Result:** new page object

  **Call shape [`pdf_append_page`](../../docs/core_catalog/bindings/document.lm2#L97685):**

  ```lm2
  document.pdf\pdfgen\pdf_append_page(input_pdf)
  ```

  **C implementation:** [pdfgen.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-816)

  Source: [pdfgen.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-251) · [LMX adapter: document.lm2:97678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97678) · [pdfgen.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-256) · [LMX adapter: document.lm2:97678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97678)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_268c763fd31be329).

  <a id="reading-method-capi_268c763fd31be329"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_height`](../../docs/core_catalog/bindings/document.lm2#L97666)

  Retrieves a PDF document height

  **Result:** height of PDF document (in points)

  **Call shape [`pdf_height`](../../docs/core_catalog/bindings/document.lm2#L97666):**

  ```lm2
  document.pdf\pdfgen\pdf_height(input_pdf)
  ```

  <a id="worked-capi_0664010e65fe2217"></a>
  **LMX example · `pdf_height`**

  Measure how far the result of `pdf_height` lies from `reference`.

  ```lm2
  float:
      observed := document.pdf\pdfgen\pdf_height(pdf), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [pdfgen.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-758)

  Source: [pdfgen.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-237) · [LMX adapter: document.lm2:97659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97659) · [pdfgen.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-242) · [LMX adapter: document.lm2:97659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97659)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0664010e65fe2217).

  <a id="reading-method-capi_0664010e65fe2217"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L97367)

  Adjust the width/height of a specific page

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_page_set_size`](../../docs/core_catalog/bindings/document.lm2#L97367):**

  ```lm2
  document.pdf\pdfgen\pdf_page_set_size(input_pdf input_page input_width input_height)
  ```

  **C implementation:** [pdfgen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-831)

  Source: [pdfgen.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-258) · [LMX adapter: document.lm2:97355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97355) · [pdfgen.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-266) · [LMX adapter: document.lm2:97355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97355)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_6c560ee1679af1ca).

  <a id="reading-method-capi_6c560ee1679af1ca"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_width`](../../docs/core_catalog/bindings/document.lm2#L97673)

  Retrieves a PDF document width

  **Result:** width of PDF document (in points)

  **Call shape [`pdf_width`](../../docs/core_catalog/bindings/document.lm2#L97673):**

  ```lm2
  document.pdf\pdfgen\pdf_width(input_pdf)
  ```

  **C implementation:** [pdfgen.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-753)

  Source: [pdfgen.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-244) · [LMX adapter: document.lm2:97659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97659) · [pdfgen.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-249) · [LMX adapter: document.lm2:97659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97659)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_69504dbf1022ce9e).

  <a id="reading-method-capi_69504dbf1022ce9e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L99586)

  **Call shape [`pdfioArrayGetSize`](../../docs/core_catalog/bindings/document.lm2#L99586):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetSize(input_a)
  ```

  **C implementation:** [pdfio-array.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-545)

  Source: [pdfio.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-151) · [LMX adapter: document.lm2:99581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99581)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_98004f45defe6c26).

  <a id="reading-method-capi_98004f45defe6c26"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L99034)

  **Call shape [`pdfioContentMatrixRotate`](../../docs/core_catalog/bindings/document.lm2#L99034):**

  ```lm2
  document.pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
  ```

  **C implementation:** [pdfio-content.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-619)

  Source: [pdfio-content.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-79) · [LMX adapter: document.lm2:99027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99027) · [pdfio-content.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-621)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2403ecd85f2ab93d).

  <a id="reading-method-capi_2403ecd85f2ab93d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L98720)

  TODO: Add number, array, string, etc. versions of pdfioFileCreateObject?

  **Call shape [`pdfioFileCreatePage`](../../docs/core_catalog/bindings/document.lm2#L98720):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
  ```

  **C implementation:** [pdfio-file.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-513)

  Source: [pdfio.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-193) · [LMX adapter: document.lm2:98712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98712) · [pdfio.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-194) · [LMX adapter: document.lm2:98712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98712)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_74341e051cc26654).

  <a id="reading-method-capi_74341e051cc26654"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

  <a id="scenario-more_data_pdfio_metadata"></a>
  **Save a PDF and read its metadata**

  Create a one-page PDF titled Field notes with explicit page dimensions. Even an empty page stream must be closed before closing the document.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  PdfioMetadata:
      return: int
      run:
          box :document.pdf\pdfio\pdfio_rect_t
          box\x1 := 0
          box\y1 := 0
          box\x2 := 200
          box\y2 := 100
          file :@document.pdf\pdfio\pdfio_file_t document.pdf\pdfioFileCreate("notes.pdf", "1.7", @box, @box, 0, 0)
          standard.assert(file != 0)
          document.pdf\pdfioFileSetTitle(file, "Field notes")
          page :@document.pdf\pdfio\pdfio_dict_t document.pdf\pdfioDictCreate(file)
          standard.assert(page != 0)
          stream :@document.pdf\pdfio\pdfio_stream_t document.pdf\pdfioFileCreatePage(file, page)
          standard.assert(stream != 0)
          standard.assert(document.pdf\pdfioStreamClose(stream))
          standard.assert(document.pdf\pdfioFileClose(file))
          file := document.pdf\pdfioFileOpen("notes.pdf", 0, 0, 0, 0)
          standard.assert(file != 0)
          standard.assert(document.pdf\pdfioFileGetNumPages(file) = 1 && standard.strcmp(document.pdf\pdfioFileGetTitle(file), "Field notes") = 0)
          standard.assert(document.pdf\pdfioFileClose(file))
          standard.assert(standard.remove("notes.pdf") = 0)
          standard.puts("PDF title: Field notes; pages: 1")
          return: 0
  ```

  Reopen the PDF and check its title and page count. The title string belongs to the open file, so compare it before closing and deleting the PDF.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.lm3&lang=en&ref=main#line-1)

- [`document.pdf\pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L99708)

  **Call shape [`pdfioFileGetNumPages`](../../docs/core_catalog/bindings/document.lm2#L99708):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetNumPages(input_pdf)
  ```

  **C implementation:** [pdfio-file.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-965)

  Source: [pdfio.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-208) · [LMX adapter: document.lm2:99698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99698)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0f84f2a6e707f7fe).

  <a id="reading-method-capi_0f84f2a6e707f7fe"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L98785)

  **Call shape [`pdfioFileGetPage`](../../docs/core_catalog/bindings/document.lm2#L98785):**

  ```lm2
  document.pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
  ```

  **C implementation:** [pdfio-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-991)

  Source: [pdfio.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-210) · [LMX adapter: document.lm2:98772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98772) · [pdfio-file.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-992)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2ab1f53e766b754d).

  <a id="reading-method-capi_2ab1f53e766b754d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L98767)

  **Call shape [`pdfioPageCopy`](../../docs/core_catalog/bindings/document.lm2#L98767):**

  ```lm2
  document.pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
  ```

  **C implementation:** [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

  Source: [pdfio.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-240) · [LMX adapter: document.lm2:98760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98760) · [pdfio-page.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3083fee127addc05).

  <a id="reading-method-capi_3083fee127addc05"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L99821)

  **Call shape [`pdfioPageGetNumStreams`](../../docs/core_catalog/bindings/document.lm2#L99821):**

  ```lm2
  document.pdf\pdfio\pdfioPageGetNumStreams(input_page)
  ```

  **C implementation:** [pdfio-page.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-141)

  Source: [pdfio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-241) · [LMX adapter: document.lm2:99816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99816) · [pdfio-page.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_1e072020267469b5).

  <a id="reading-method-capi_1e072020267469b5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98933)

  **Call shape [`pdfioPageOpenStream`](../../docs/core_catalog/bindings/document.lm2#L98933):**

  ```lm2
  document.pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
  ```

  **C implementation:** [pdfio-page.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-162)

  Source: [pdfio.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-242) · [LMX adapter: document.lm2:98924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98924) · [pdfio-page.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_efb75499db865525).

  <a id="reading-method-capi_efb75499db865525"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L99929)

  **Call shape [`ttfGetCapHeight`](../../docs/core_catalog/bindings/document.lm2#L99929):**

  ```lm2
  document.pdf\pdfio\ttfGetCapHeight(input_font)
  ```

  **C implementation:** [ttf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-493)

  Source: [ttf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-89) · [LMX adapter: document.lm2:99919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99919)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_758866442027eea6).

  <a id="reading-method-capi_758866442027eea6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99552)

  **Call shape [`ttfGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99552):**

  ```lm2
  document.pdf\pdfio\ttfGetWidth(input_font input_ch)
  ```

  **C implementation:** [ttf.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-761)

  Source: [ttf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-102) · [LMX adapter: document.lm2:99545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99545) · [ttf.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-762)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_50a773a03e338300).

  <a id="reading-method-capi_50a773a03e338300"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L99949)

  **Call shape [`ttfGetXHeight`](../../docs/core_catalog/bindings/document.lm2#L99949):**

  ```lm2
  document.pdf\pdfio\ttfGetXHeight(input_font)
  ```

  **C implementation:** [ttf.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-785)

  Source: [ttf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-104) · [LMX adapter: document.lm2:99919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99919)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_46f241ec40a24c41).

  <a id="reading-method-capi_46f241ec40a24c41"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

<a id="example-capi_69504dbf1022ce9e"></a>
### LMX example · `pdf_width`

Create a PDF document 300 points wide and 200 points high. Leave a 20-point margin on each side.

```lm2
TextWidth:
    const: page :@document.pdf\pdfgen\struct_pdf_doc
    return: float
    run:
        width :float document.pdf\pdfgen\pdf_width(page)
        return: width - 40.0
```

Subtracting both margins gives a text width of 260 points. The document need not be saved first.

[`pdf_width`](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_69504dbf1022ce9e) · [Reference inputs](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/documents_pdfgen.help.lm2#L60)

**Practical examples**

- [Build a PDF page containing text](../../docs/core_catalog/bindings/help/documents_pdfgen.md#scenario-more_data_pdfgen_page)

<a id="example-capi_98004f45defe6c26"></a>
### LMX example · `pdfioArrayGetSize`

Create an array in an open PDF and append 1 and 2 with `pdfioArrayAppendNumber`. Find the number of readable elements.

```lm2
PdfArraySize:
    numbers :@document.pdf\pdfio\pdfio_array_t
    return: size_t
    run:
        return: document.pdf\pdfio\pdfioArrayGetSize(numbers)
```

The size is 2. The last element has zero-based index 1.

[`pdfioArrayGetSize`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_98004f45defe6c26) · [Reference inputs](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/pdf_extra_pdfio.help.lm2#L61)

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

- [`document.pdf\pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L97314)

  Add a text string to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_text`](../../docs/core_catalog/bindings/document.lm2#L97314):**

  ```lm2
  document.pdf\pdfgen\pdf_add_text(input_pdf input_page input_text input_size input_xoff input_yoff input_colour)
  ```

  **C implementation:** [pdfgen.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1338)

  Source: [pdfgen.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-285) · [LMX adapter: document.lm2:97297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97297) · [pdfgen.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-296) · [LMX adapter: document.lm2:97297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97297)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_030ad8ee2780a076).

  <a id="reading-method-capi_030ad8ee2780a076"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L97292)

  Add a text string to the document, making it wrap if it is too long

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_text_wrap`](../../docs/core_catalog/bindings/document.lm2#L97292):**

  ```lm2
  document.pdf\pdfgen\pdf_add_text_wrap(input_pdf input_page input_text input_size input_xoff input_yoff input_colour input_wrap_width input_align input_height)
  ```

  **C implementation:** [pdfgen.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1675)

  Source: [pdfgen.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-300) · [LMX adapter: document.lm2:97269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97269) · [pdfgen.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-315) · [LMX adapter: document.lm2:97269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97269)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_8fc3a9675c1fc27c).

  <a id="reading-method-capi_8fc3a9675c1fc27c"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L97250)

  Calculate the width of a given string in the current font

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_get_font_text_width`](../../docs/core_catalog/bindings/document.lm2#L97250):**

  ```lm2
  document.pdf\pdfgen\pdf_get_font_text_width(input_pdf input_font_name input_text input_size input_text_width)
  ```

  **C implementation:** [pdfgen.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1654)

  Source: [pdfgen.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-220) · [LMX adapter: document.lm2:97234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97234) · [pdfgen.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-234) · [LMX adapter: document.lm2:97234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97234)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_c6041e80ea268b49).

  <a id="reading-method-capi_c6041e80ea268b49"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L97229)

  Sets the font to use for text objects. Default value is Times-Roman if this function is not called.

  **Result:** < 0 on failure, 0 on success

  **Call shape [`pdf_set_font`](../../docs/core_catalog/bindings/document.lm2#L97229):**

  ```lm2
  document.pdf\pdfgen\pdf_set_font(input_pdf input_font)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the font to use for text objects. Default value is Times-Roman if this function is not called.

  Note: The font selection should be done before text is output, and will remain until pdf_set_font is called again.

  </details>

  **C implementation:** [pdfgen.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-789)

  Source: [pdfgen.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-205) · [LMX adapter: document.lm2:97217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97217) · [pdfgen.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-218) · [LMX adapter: document.lm2:97217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97217)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_5281e01e5fb4f699).

  <a id="reading-method-capi_5281e01e5fb4f699"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L97926)

  **Call shape [`pdfioArrayAppendString`](../../docs/core_catalog/bindings/document.lm2#L97926):**

  ```lm2
  document.pdf\pdfio\pdfioArrayAppendString(input_a input_value)
  ```

  **C implementation:** [pdfio-array.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-232)

  Source: [pdfio.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-140) · [LMX adapter: document.lm2:97913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97913) · [pdfio-array.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d88155222432ef01).

  <a id="reading-method-capi_d88155222432ef01"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L98017)

  **Call shape [`pdfioArrayGetString`](../../docs/core_catalog/bindings/document.lm2#L98017):**

  ```lm2
  document.pdf\pdfio\pdfioArrayGetString(input_a input_n)
  ```

  **C implementation:** [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

  Source: [pdfio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-152) · [LMX adapter: document.lm2:98004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98004) · [pdfio-array.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_ad8f8df992374a2f).

  <a id="reading-method-capi_ad8f8df992374a2f"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L99129)

  **Call shape [`pdfioContentSetTextCharacterSpacing`](../../docs/core_catalog/bindings/document.lm2#L99129):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
  ```

  **C implementation:** [pdfio-content.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1066)

  Source: [pdfio-content.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-110) · [LMX adapter: document.lm2:99122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99122) · [pdfio-content.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1068)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6401884f7c91839b).

  <a id="reading-method-capi_6401884f7c91839b"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L98976)

  **Call shape [`pdfioContentSetTextFont`](../../docs/core_catalog/bindings/document.lm2#L98976):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
  ```

  **C implementation:** [pdfio-content.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1079)

  Source: [pdfio-content.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-111) · [LMX adapter: document.lm2:98967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98967) · [pdfio-content.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_03b7d4f811c0fc36).

  <a id="reading-method-capi_03b7d4f811c0fc36"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L99085)

  **Call shape [`pdfioContentSetTextLeading`](../../docs/core_catalog/bindings/document.lm2#L99085):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
  ```

  **C implementation:** [pdfio-content.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1093)

  Source: [pdfio-content.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-112) · [LMX adapter: document.lm2:99078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99078) · [pdfio-content.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1095)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_29f7c0baad9d8d47).

  <a id="reading-method-capi_29f7c0baad9d8d47"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L99465)

  **Call shape [`pdfioContentSetTextMatrix`](../../docs/core_catalog/bindings/document.lm2#L99465):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
  ```

  **C implementation:** [pdfio-content.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1106)

  Source: [pdfio-content.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-113) · [LMX adapter: document.lm2:99452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99452) · [pdfio-content.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1108)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_4da7e77588c4850a).

  <a id="reading-method-capi_4da7e77588c4850a"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L99477)

  **Call shape [`pdfioContentSetTextRenderingMode`](../../docs/core_catalog/bindings/document.lm2#L99477):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
  ```

  **C implementation:** [pdfio-content.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1119)

  Source: [pdfio-content.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-114) · [LMX adapter: document.lm2:99470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99470) · [pdfio-content.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1121)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3f51cac8b6bee61d).

  <a id="reading-method-capi_3f51cac8b6bee61d"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L99118)

  **Call shape [`pdfioContentSetTextRise`](../../docs/core_catalog/bindings/document.lm2#L99118):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
  ```

  **C implementation:** [pdfio-content.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1132)

  Source: [pdfio-content.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-115) · [LMX adapter: document.lm2:99111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99111) · [pdfio-content.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1134)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_50dd6ba19cf64f1c).

  <a id="reading-method-capi_50dd6ba19cf64f1c"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L99135)

  **Call shape [`pdfioContentSetTextWordSpacing`](../../docs/core_catalog/bindings/document.lm2#L99135):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
  ```

  **C implementation:** [pdfio-content.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1145)

  Source: [pdfio-content.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-116) · [LMX adapter: document.lm2:99122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99122) · [pdfio-content.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1147)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_27099eb5337c6964).

  <a id="reading-method-capi_27099eb5337c6964"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L99107)

  **Call shape [`pdfioContentSetTextXScaling`](../../docs/core_catalog/bindings/document.lm2#L99107):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
  ```

  **C implementation:** [pdfio-content.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1158)

  Source: [pdfio-content.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-117) · [LMX adapter: document.lm2:99100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99100) · [pdfio-content.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1160)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2ba44347923507e0).

  <a id="reading-method-capi_2ba44347923507e0"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L99861)

  **Call shape [`pdfioContentTextBegin`](../../docs/core_catalog/bindings/document.lm2#L99861):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextBegin(input_st)
  ```

  **C implementation:** [pdfio-content.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1182)

  Source: [pdfio-content.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-119) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826) · [pdfio-content.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1183)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bd3e56e483ff65c1).

  <a id="reading-method-capi_bd3e56e483ff65c1"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L99866)

  **Call shape [`pdfioContentTextEnd`](../../docs/core_catalog/bindings/document.lm2#L99866):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextEnd(input_st)
  ```

  **C implementation:** [pdfio-content.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1194)

  Source: [pdfio-content.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-120) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_08756c8eda5dfd77).

  <a id="reading-method-capi_08756c8eda5dfd77"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L98895)

  **Call shape [`pdfioContentTextMeasure`](../../docs/core_catalog/bindings/document.lm2#L98895):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
  ```

  **C implementation:** [pdfio-content.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1211)

  Source: [pdfio-content.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-121) · [LMX adapter: document.lm2:98886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98886) · [pdfio-content.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1212)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7c49212f4010fba2).

  <a id="reading-method-capi_7c49212f4010fba2"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L99178)

  **Call shape [`pdfioContentTextMoveLine`](../../docs/core_catalog/bindings/document.lm2#L99178):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
  ```

  **C implementation:** [pdfio-content.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1339)

  Source: [pdfio-content.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-122) · [LMX adapter: document.lm2:99163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99163) · [pdfio-content.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1340)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2a9729c147729077).

  <a id="reading-method-capi_2a9729c147729077"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99185)

  **Call shape [`pdfioContentTextMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99185):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
  ```

  **C implementation:** [pdfio-content.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1353)

  Source: [pdfio-content.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-123) · [LMX adapter: document.lm2:99163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99163) · [pdfio-content.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1354)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_103b6013ebcf958c).

  <a id="reading-method-capi_103b6013ebcf958c"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L99871)

  **Call shape [`pdfioContentTextNewLine`](../../docs/core_catalog/bindings/document.lm2#L99871):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextNewLine(input_st)
  ```

  **C implementation:** [pdfio-content.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1369)

  Source: [pdfio-content.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-124) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826) · [pdfio-content.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1370)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_24b7490dcaf81833).

  <a id="reading-method-capi_24b7490dcaf81833"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L99355)

  **Call shape [`pdfioContentTextNewLineShow`](../../docs/core_catalog/bindings/document.lm2#L99355):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
  ```

  **C implementation:** [pdfio-content.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1402)

  Source: [pdfio-content.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-125) · [LMX adapter: document.lm2:99343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99343) · [pdfio-content.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1405)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_239f77af6a6b69bf).

  <a id="reading-method-capi_239f77af6a6b69bf"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextNewLineShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc)

  **Call form `pdfioContentTextNewLineShowf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-content.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1452)

  Source: [pdfio-content.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-126) · [LMX description: pdf_extra_pdfio.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-136) · [pdfio-content.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1455)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5b95c2427c2d51dc).

  <a id="reading-method-capi_5b95c2427c2d51dc"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L99876)

  **Call shape [`pdfioContentTextNextLine`](../../docs/core_catalog/bindings/document.lm2#L99876):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextNextLine(input_st)
  ```

  **C implementation:** [pdfio-content.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1383)

  Source: [pdfio-content.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-127) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826) · [pdfio-content.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1384)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_75cd13b37193d279).

  <a id="reading-method-capi_75cd13b37193d279"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L99405)

  **Call shape [`pdfioContentTextShow`](../../docs/core_catalog/bindings/document.lm2#L99405):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
  ```

  **C implementation:** [pdfio-content.c:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1483)

  Source: [pdfio-content.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-128) · [LMX adapter: document.lm2:99396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99396) · [pdfio-content.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1486)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_56b6686b30dd04be).

  <a id="reading-method-capi_56b6686b30dd04be"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L99423)

  **Call shape [`pdfioContentTextShowJustified`](../../docs/core_catalog/bindings/document.lm2#L99423):**

  ```lm2
  document.pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
  ```

  **C implementation:** [pdfio-content.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1549)

  Source: [pdfio-content.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-130) · [LMX adapter: document.lm2:99410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99410) · [pdfio-content.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1554)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_55c177b6b7717180).

  <a id="reading-method-capi_55c177b6b7717180"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioContentTextShowf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4)

  **Call form `pdfioContentTextShowf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-content.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1512)

  Source: [pdfio-content.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-129) · [LMX description: pdf_extra_pdfio.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-140) · [pdfio-content.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1515)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_65eedb18d8721ca4).

  <a id="reading-method-capi_65eedb18d8721ca4"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L98144)

  **Call shape [`pdfioDictGetString`](../../docs/core_catalog/bindings/document.lm2#L98144):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetString(input_dict input_key)
  ```

  **C implementation:** [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

  Source: [pdfio.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-170) · [LMX adapter: document.lm2:98131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98131) · [pdfio-dict.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_450b4d135b979dfd).

  <a id="reading-method-capi_450b4d135b979dfd"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L98242)

  **Call shape [`pdfioDictSetString`](../../docs/core_catalog/bindings/document.lm2#L98242):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

  Source: [pdfio.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-183) · [LMX adapter: document.lm2:98227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98227) · [pdfio-dict.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0ca0e8a64b666478).

  <a id="reading-method-capi_0ca0e8a64b666478"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetStringf`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b)

  **Call form `pdfioDictSetStringf`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-dict.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1026)

  Source: [pdfio.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-184) · [LMX description: pdf_extra_pdfio.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-169) · [pdfio-dict.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1027)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7ded590aebc08b0b).

  <a id="reading-method-capi_7ded590aebc08b0b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L98454)

  **Call shape [`pdfioFileCreateFontObjFromBase`](../../docs/core_catalog/bindings/document.lm2#L98454):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
  ```

  **C implementation:** [pdfio-content.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1708)

  Source: [pdfio-content.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-134) · [LMX adapter: document.lm2:98447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98447) · [pdfio-content.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1710)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8970ad8773ffa630).

  <a id="reading-method-capi_8970ad8773ffa630"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98633)

  **Call shape [`pdfioFileCreateFontObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98633):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
  ```

  **C implementation:** [pdfio-content.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1768)

  Source: [pdfio-content.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-135) · [LMX adapter: document.lm2:98622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98622) · [pdfio-content.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1770)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_62d9dbc86026d62f).

  <a id="reading-method-capi_62d9dbc86026d62f"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98567)

  **Call shape [`pdfioFileCreateFontObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98567):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
  ```

  **C implementation:** [pdfio-content.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1843)

  Source: [pdfio-content.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-136) · [LMX adapter: document.lm2:98558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98558) · [pdfio-content.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1845)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_541b7818418f4d20).

  <a id="reading-method-capi_541b7818418f4d20"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L98482)

  **Call shape [`pdfioFileCreateStringObj`](../../docs/core_catalog/bindings/document.lm2#L98482):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
  ```

  **C implementation:** [pdfio-file.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-592)

  Source: [pdfio.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-195) · [LMX adapter: document.lm2:98475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98475) · [pdfio-file.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-593)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_abf103b33629f376).

  <a id="reading-method-capi_abf103b33629f376"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L98355)

  **Call shape [`pdfioPageDictAddFont`](../../docs/core_catalog/bindings/document.lm2#L98355):**

  ```lm2
  document.pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
  ```

  **C implementation:** [pdfio-content.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2379)

  Source: [pdfio-content.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-149) · [LMX adapter: document.lm2:98346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98346) · [pdfio-content.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2380)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_594e29f8a624b1d9).

  <a id="reading-method-capi_594e29f8a624b1d9"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`document.pdf\pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L99367)

  **Call shape [`pdfioStreamPutChar`](../../docs/core_catalog/bindings/document.lm2#L99367):**

  ```lm2
  document.pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
  ```

  **C implementation:** [pdfio-stream.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-740)

  Source: [pdfio.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-249) · [LMX adapter: document.lm2:99360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99360) · [pdfio-stream.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_9577cb75de8d6e2a).

  <a id="reading-method-capi_9577cb75de8d6e2a"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L98471)

  **Call shape [`pdfioStringCreate`](../../docs/core_catalog/bindings/document.lm2#L98471):**

  ```lm2
  document.pdf\pdfio\pdfioStringCreate(input_pdf input_s)
  ```

  **C implementation:** [pdfio-string.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-717)

  Source: [pdfio.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-254) · [LMX adapter: document.lm2:98464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98464) · [pdfio-string.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8f39231666704616).

  <a id="reading-method-capi_8f39231666704616"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioStringCreatef`](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d)

  **Call form `pdfioStringCreatef`:** variadic arguments require a finite typed specialization

  **C implementation:** [pdfio-string.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-793)

  Source: [pdfio.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-255) · [LMX description: pdf_extra_pdfio.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-248) · [pdfio-string.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-795)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c9bc6f4ed40c468d).

  <a id="reading-method-capi_c9bc6f4ed40c468d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L99939)

  **Call shape [`ttfGetMaxChar`](../../docs/core_catalog/bindings/document.lm2#L99939):**

  ```lm2
  document.pdf\pdfio\ttfGetMaxChar(input_font)
  ```

  **C implementation:** [ttf.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-672)

  Source: [ttf.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-95) · [LMX adapter: document.lm2:99919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99919)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c1df1181096df88e).

  <a id="reading-method-capi_c1df1181096df88e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L99944)

  **Call shape [`ttfGetMinChar`](../../docs/core_catalog/bindings/document.lm2#L99944):**

  ```lm2
  document.pdf\pdfio\ttfGetMinChar(input_font)
  ```

  **C implementation:** [ttf.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-683)

  Source: [ttf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-96) · [LMX adapter: document.lm2:99919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99919)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_80748c972ef52cd0).

  <a id="reading-method-capi_80748c972ef52cd0"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L99967)

  **Call shape [`ttfGetNumFonts`](../../docs/core_catalog/bindings/document.lm2#L99967):**

  ```lm2
  document.pdf\pdfio\ttfGetNumFonts(input_font)
  ```

  <a id="worked-capi_2dc6f4ffcce21db2"></a>
  **LMX example · `ttfGetNumFonts`**

  Compare the result of `ttfGetNumFonts` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.pdf\pdfio\ttfGetNumFonts(font)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [ttf.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-694)

  Source: [ttf.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-97) · [LMX adapter: document.lm2:99962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99962)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2dc6f4ffcce21db2).

  <a id="reading-method-capi_2dc6f4ffcce21db2"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

<a id="purpose-drawing"></a>
## Graphics and colors

Build a path from lines and curves, then stroke or fill it. Color, line width, coordinate transforms and clipping define drawing state.

| Arguments | Meaning and use |
| --- | --- |
| `st`, `pdf`, `page`, `dict` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `y`, `x`, `width`, `height`, `x1`, `y1`, `x2`, `y2` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `colour`, `border_width`, `even_odd`, `fill_colour`, `m`, `stroke_colour`, `stroke_width`, `radius` | Stroke/fill colors, width and path geometry. A matrix/scales transforms coordinates, and even_odd selects the fill rule. |
| `g`, `r`, `b`, `num_colors`, `name`, `c`, `m`, `k` | RGB/CMYK components, color-space settings or an array of drawing commands with its operation count. |

- [`document.pdf\pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L97631)

  Add a barcode to the document

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_barcode`](../../docs/core_catalog/bindings/document.lm2#L97631):**

  ```lm2
  document.pdf\pdfgen\pdf_add_barcode(input_pdf input_page input_code input_x input_y input_width input_height input_string input_colour)
  ```

  **C implementation:** [pdfgen.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2237)

  Source: [pdfgen.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-507) · [LMX adapter: document.lm2:97611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97611) · [pdfgen.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-520) · [LMX adapter: document.lm2:97611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97611)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_2c32cb1db1b808a6).

  <a id="reading-method-capi_2c32cb1db1b808a6"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L97587)

  Add a circle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_circle`](../../docs/core_catalog/bindings/document.lm2#L97587):**

  ```lm2
  document.pdf\pdfgen\pdf_add_circle(input_pdf input_page input_x input_y input_radius input_width input_colour input_fill_colour)
  ```

  **C implementation:** [pdfgen.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1948)

  Source: [pdfgen.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-408) · [LMX adapter: document.lm2:97570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97570) · [pdfgen.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-420) · [LMX adapter: document.lm2:97570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97570)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b30090617c8d9753).

  <a id="reading-method-capi_b30090617c8d9753"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L97654)

  Add a custom path to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_custom_path`](../../docs/core_catalog/bindings/document.lm2#L97654):**

  ```lm2
  document.pdf\pdfgen\pdf_add_custom_path(input_pdf input_page input_operations input_operation_count input_stroke_width input_stroke_colour input_fill_colour)
  ```

  **C implementation:** [pdfgen.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1840)

  Source: [pdfgen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-375) · [LMX adapter: document.lm2:97636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97636) · [pdfgen.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-386) · [LMX adapter: document.lm2:97636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97636)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_ca42ffc3b9d6c9a9).

  <a id="reading-method-capi_ca42ffc3b9d6c9a9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L97337)

  Add a filled polygon to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_filled_polygon`](../../docs/core_catalog/bindings/document.lm2#L97337):**

  ```lm2
  document.pdf\pdfgen\pdf_add_filled_polygon(input_pdf input_page input_x input_y input_count input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2013)

  Source: [pdfgen.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-471) · [LMX adapter: document.lm2:97319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97319) · [pdfgen.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-482) · [LMX adapter: document.lm2:97319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97319)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_75e90b0934ed70ed).

  <a id="reading-method-capi_75e90b0934ed70ed"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97551)

  Add a filled rectangle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_filled_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97551):**

  ```lm2
  document.pdf\pdfgen\pdf_add_filled_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1974)

  Source: [pdfgen.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-440) · [LMX adapter: document.lm2:97534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97534) · [pdfgen.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-452) · [LMX adapter: document.lm2:97534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97534)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_b2271a8e19431571).

  <a id="reading-method-capi_b2271a8e19431571"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L97530)

  Add a line to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_line`](../../docs/core_catalog/bindings/document.lm2#L97530):**

  ```lm2
  document.pdf\pdfgen\pdf_add_line(input_pdf input_page input_x1 input_y1 input_x2 input_y2 input_width input_colour)
  ```

  <a id="worked-capi_02378b6a48c3d7be"></a>
  **LMX example · `pdf_add_line`**

  The fragment creates a 200×100 page and draws the line in PDF_BLACK.

  ```lm2
  pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdfgen\pdf_create(200 100 0)
  page :@document.pdf\pdfgen\struct_pdf_object document.pdf\pdfgen\pdf_append_page(pdf)
  document.pdf\pdfgen\pdf_add_line(pdf page 50.0 40.0 150.0 40.0 2.0 documents_pdfgen.PDF_BLACK())
  ```

  This draws a horizontal line 100 points long and 2 points thick. Both endpoints have y = 40.

  **C implementation:** [pdfgen.c:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1786)

  Source: [pdfgen.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-320) · [LMX adapter: document.lm2:97513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97513) · [pdfgen.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-332) · [LMX adapter: document.lm2:97513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97513)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_02378b6a48c3d7be).

  <a id="reading-method-capi_02378b6a48c3d7be"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97565)

  Add an outline rectangle to the document

  **Result:** 0 on success, < 0 on failure

  **Call shape [`pdf_add_rectangle`](../../docs/core_catalog/bindings/document.lm2#L97565):**

  ```lm2
  document.pdf\pdfgen\pdf_add_rectangle(input_pdf input_page input_x input_y input_width input_height input_border_width input_colour)
  ```

  **C implementation:** [pdfgen.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1956)

  Source: [pdfgen.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-424) · [LMX adapter: document.lm2:97534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97534) · [pdfgen.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-436) · [LMX adapter: document.lm2:97534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97534)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_0fc9f8b49fc9e63b).

  <a id="reading-method-capi_0fc9f8b49fc9e63b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L97487)

  Add a raw 24 bit per pixel RGB buffer as an image to the document

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_rgb24`](../../docs/core_catalog/bindings/document.lm2#L97487):**

  ```lm2
  document.pdf\pdfgen\pdf_add_rgb24(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_width input_height)
  ```

  **C implementation:** [pdfgen.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2502)

  Source: [pdfgen.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-541) · [LMX adapter: document.lm2:97468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97468) · [pdfgen.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-554) · [LMX adapter: document.lm2:97468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97468)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_61b9e555f702f33d).

  <a id="reading-method-capi_61b9e555f702f33d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L98745)

  Functions...

  **Call shape [`pdfioArrayCreateColorFromICCObj`](../../docs/core_catalog/bindings/document.lm2#L98745):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Color array functions...

  </details>

  **C implementation:** [pdfio-content.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-200)

  Source: [pdfio-content.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-60) · [LMX adapter: document.lm2:98737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98737) · [pdfio-content.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-65) · [LMX adapter: document.lm2:98737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98737)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6a19a7e1fd01e939).

  <a id="reading-method-capi_6a19a7e1fd01e939"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L98828)

  **Call shape [`pdfioArrayCreateColorFromMatrix`](../../docs/core_catalog/bindings/document.lm2#L98828):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
  ```

  **C implementation:** [pdfio-content.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-227)

  Source: [pdfio-content.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-66) · [LMX adapter: document.lm2:98815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98815) · [pdfio-content.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0cc06e5fcf141931).

  <a id="reading-method-capi_0cc06e5fcf141931"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L98810)

  **Call shape [`pdfioArrayCreateColorFromPalette`](../../docs/core_catalog/bindings/document.lm2#L98810):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
  ```

  **C implementation:** [pdfio-content.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-313)

  Source: [pdfio-content.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-67) · [LMX adapter: document.lm2:98801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98801) · [pdfio-content.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-316)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_d8c292ef14facb46).

  <a id="reading-method-capi_d8c292ef14facb46"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L98850)

  **Call shape [`pdfioArrayCreateColorFromPrimaries`](../../docs/core_catalog/bindings/document.lm2#L98850):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
  ```

  **C implementation:** [pdfio-content.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-343)

  Source: [pdfio-content.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-68) · [LMX adapter: document.lm2:98833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98833) · [pdfio-content.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-353)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c0d0ef9dd3498f50).

  <a id="reading-method-capi_c0d0ef9dd3498f50"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L98864)

  **Call shape [`pdfioArrayCreateColorFromStandard`](../../docs/core_catalog/bindings/document.lm2#L98864):**

  ```lm2
  document.pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
  ```

  **C implementation:** [pdfio-content.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-419)

  Source: [pdfio-content.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-69) · [LMX adapter: document.lm2:98855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98855) · [pdfio-content.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-422)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_b18764a8e7aae02e).

  <a id="reading-method-capi_b18764a8e7aae02e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L99379)

  **Call shape [`pdfioContentClip`](../../docs/core_catalog/bindings/document.lm2#L99379):**

  ```lm2
  document.pdf\pdfio\pdfioContentClip(input_st input_even_odd)
  ```

  **C implementation:** [pdfio-content.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-529)

  Source: [pdfio-content.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-73) · [LMX adapter: document.lm2:99372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99372) · [pdfio-content.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-531)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_736ccbbdc5748892).

  <a id="reading-method-capi_736ccbbdc5748892"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L99385)

  **Call shape [`pdfioContentFill`](../../docs/core_catalog/bindings/document.lm2#L99385):**

  ```lm2
  document.pdf\pdfio\pdfioContentFill(input_st input_even_odd)
  ```

  **C implementation:** [pdfio-content.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-579)

  Source: [pdfio-content.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-76) · [LMX adapter: document.lm2:99372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99372) · [pdfio-content.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-581)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_62290b2cd4956539).

  <a id="reading-method-capi_62290b2cd4956539"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L99391)

  **Call shape [`pdfioContentFillAndStroke`](../../docs/core_catalog/bindings/document.lm2#L99391):**

  ```lm2
  document.pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
  ```

  **C implementation:** [pdfio-content.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-592)

  Source: [pdfio-content.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-77) · [LMX adapter: document.lm2:99372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99372) · [pdfio-content.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-594)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8a825eddf831991a).

  <a id="reading-method-capi_8a825eddf831991a"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L99836)

  **Call shape [`pdfioContentPathClose`](../../docs/core_catalog/bindings/document.lm2#L99836):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathClose(input_st)
  ```

  **C implementation:** [pdfio-content.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-666)

  Source: [pdfio-content.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-82) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826) · [pdfio-content.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-667)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2b074edc7cba1d7b).

  <a id="reading-method-capi_2b074edc7cba1d7b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L99338)

  **Call shape [`pdfioContentPathCurve`](../../docs/core_catalog/bindings/document.lm2#L99338):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
  ```

  **C implementation:** [pdfio-content.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-678)

  Source: [pdfio-content.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-83) · [LMX adapter: document.lm2:99326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99326) · [pdfio-content.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-679)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_2400790a543ab6c5).

  <a id="reading-method-capi_2400790a543ab6c5"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L99293)

  **Call shape [`pdfioContentPathCurve13`](../../docs/core_catalog/bindings/document.lm2#L99293):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
  ```

  **C implementation:** [pdfio-content.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-696)

  Source: [pdfio-content.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-84) · [LMX adapter: document.lm2:99283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99283) · [pdfio-content.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-697)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_05c139fa17f813f9).

  <a id="reading-method-capi_05c139fa17f813f9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L99307)

  **Call shape [`pdfioContentPathCurve23`](../../docs/core_catalog/bindings/document.lm2#L99307):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
  ```

  **C implementation:** [pdfio-content.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-712)

  Source: [pdfio-content.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-85) · [LMX adapter: document.lm2:99297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99297) · [pdfio-content.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-713)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_59db04057fa6c94d).

  <a id="reading-method-capi_59db04057fa6c94d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L99841)

  **Call shape [`pdfioContentPathEnd`](../../docs/core_catalog/bindings/document.lm2#L99841):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathEnd(input_st)
  ```

  **C implementation:** [pdfio-content.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-730)

  Source: [pdfio-content.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-86) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_142547a1f5f81c48).

  <a id="reading-method-capi_142547a1f5f81c48"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L99197)

  **Call shape [`pdfioContentPathLineTo`](../../docs/core_catalog/bindings/document.lm2#L99197):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
  ```

  **C implementation:** [pdfio-content.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-741)

  Source: [pdfio-content.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-87) · [LMX adapter: document.lm2:99189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99189) · [pdfio-content.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-742)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6dc1da7d167950b7).

  <a id="reading-method-capi_6dc1da7d167950b7"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99204)

  **Call shape [`pdfioContentPathMoveTo`](../../docs/core_catalog/bindings/document.lm2#L99204):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
  ```

  **C implementation:** [pdfio-content.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-755)

  Source: [pdfio-content.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-88) · [LMX adapter: document.lm2:99189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99189) · [pdfio-content.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_7151ed5598ab2762).

  <a id="reading-method-capi_7151ed5598ab2762"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L99321)

  **Call shape [`pdfioContentPathRect`](../../docs/core_catalog/bindings/document.lm2#L99321):**

  ```lm2
  document.pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
  ```

  **C implementation:** [pdfio-content.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-769)

  Source: [pdfio-content.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-89) · [LMX adapter: document.lm2:99311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99311) · [pdfio-content.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-774)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_21145a614bd24101).

  <a id="reading-method-capi_21145a614bd24101"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L99218)

  **Call shape [`pdfioContentSetDashPattern`](../../docs/core_catalog/bindings/document.lm2#L99218):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
  ```

  **C implementation:** [pdfio-content.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-811)

  Source: [pdfio-content.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-92) · [LMX adapter: document.lm2:99209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99209) · [pdfio-content.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-815)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_69971e4747beb8d0).

  <a id="reading-method-capi_69971e4747beb8d0"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99270)

  **Call shape [`pdfioContentSetFillColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99270):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **C implementation:** [pdfio-content.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-831)

  Source: [pdfio-content.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-93) · [LMX adapter: document.lm2:99260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99260) · [pdfio-content.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-833)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f23cadd76c510abc).

  <a id="reading-method-capi_f23cadd76c510abc"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99056)

  **Call shape [`pdfioContentSetFillColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99056):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-847)

  Source: [pdfio-content.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-94) · [LMX adapter: document.lm2:99049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99049) · [pdfio-content.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-849)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_5c45572c435e16bc).

  <a id="reading-method-capi_5c45572c435e16bc"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99231)

  **Call shape [`pdfioContentSetFillColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99231):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-860)

  Source: [pdfio-content.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-95) · [LMX adapter: document.lm2:99222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99222) · [pdfio-content.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-864)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0941b04df0008f97).

  <a id="reading-method-capi_0941b04df0008f97"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L99062)

  **Call shape [`pdfioContentSetFillColorGray`](../../docs/core_catalog/bindings/document.lm2#L99062):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-875)

  Source: [pdfio-content.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-96) · [LMX adapter: document.lm2:99049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99049) · [pdfio-content.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-877)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_3617514c1a1f72d2).

  <a id="reading-method-capi_3617514c1a1f72d2"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99239)

  **Call shape [`pdfioContentSetFillColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99239):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-888)

  Source: [pdfio-content.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-97) · [LMX adapter: document.lm2:99222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99222) · [pdfio-content.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-892)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6fa5184ba3e03fa0).

  <a id="reading-method-capi_6fa5184ba3e03fa0"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98945)

  **Call shape [`pdfioContentSetFillColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98945):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
  ```

  **C implementation:** [pdfio-content.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-903)

  Source: [pdfio-content.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-98) · [LMX adapter: document.lm2:98938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98938) · [pdfio-content.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-905)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_14e2a08904d3f6f9).

  <a id="reading-method-capi_14e2a08904d3f6f9"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L99435)

  **Call shape [`pdfioContentSetLineCap`](../../docs/core_catalog/bindings/document.lm2#L99435):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
  ```

  **C implementation:** [pdfio-content.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-929)

  Source: [pdfio-content.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-100) · [LMX adapter: document.lm2:99428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99428) · [pdfio-content.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-931)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a1aa5ddfe4ff2e85).

  <a id="reading-method-capi_a1aa5ddfe4ff2e85"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L99447)

  **Call shape [`pdfioContentSetLineJoin`](../../docs/core_catalog/bindings/document.lm2#L99447):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
  ```

  **C implementation:** [pdfio-content.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-942)

  Source: [pdfio-content.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-101) · [LMX adapter: document.lm2:99440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99440) · [pdfio-content.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-944)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_71e76462834d4d55).

  <a id="reading-method-capi_71e76462834d4d55"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L99146)

  **Call shape [`pdfioContentSetLineWidth`](../../docs/core_catalog/bindings/document.lm2#L99146):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
  ```

  **C implementation:** [pdfio-content.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-955)

  Source: [pdfio-content.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-102) · [LMX adapter: document.lm2:99139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99139) · [pdfio-content.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-956)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_eb2a06a86ad24845).

  <a id="reading-method-capi_eb2a06a86ad24845"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99279)

  **Call shape [`pdfioContentSetStrokeColorDeviceCMYK`](../../docs/core_catalog/bindings/document.lm2#L99279):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
  ```

  **C implementation:** [pdfio-content.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-981)

  Source: [pdfio-content.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-104) · [LMX adapter: document.lm2:99260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99260) · [pdfio-content.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-983)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_326b2d5f095e7a9d).

  <a id="reading-method-capi_326b2d5f095e7a9d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99068)

  **Call shape [`pdfioContentSetStrokeColorDeviceGray`](../../docs/core_catalog/bindings/document.lm2#L99068):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-997)

  Source: [pdfio-content.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-105) · [LMX adapter: document.lm2:99049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99049) · [pdfio-content.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-999)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8edeff5831e9d58b).

  <a id="reading-method-capi_8edeff5831e9d58b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99247)

  **Call shape [`pdfioContentSetStrokeColorDeviceRGB`](../../docs/core_catalog/bindings/document.lm2#L99247):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1010)

  Source: [pdfio-content.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-106) · [LMX adapter: document.lm2:99222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99222) · [pdfio-content.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1014)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_453b81892e90f9cf).

  <a id="reading-method-capi_453b81892e90f9cf"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L99074)

  **Call shape [`pdfioContentSetStrokeColorGray`](../../docs/core_catalog/bindings/document.lm2#L99074):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
  ```

  **C implementation:** [pdfio-content.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1025)

  Source: [pdfio-content.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-107) · [LMX adapter: document.lm2:99049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99049) · [pdfio-content.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1027)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_8e84516cba91447b).

  <a id="reading-method-capi_8e84516cba91447b"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99255)

  **Call shape [`pdfioContentSetStrokeColorRGB`](../../docs/core_catalog/bindings/document.lm2#L99255):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
  ```

  **C implementation:** [pdfio-content.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1038)

  Source: [pdfio-content.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-108) · [LMX adapter: document.lm2:99222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99222) · [pdfio-content.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1042)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_c4ab5b17c9b3613d).

  <a id="reading-method-capi_c4ab5b17c9b3613d"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98951)

  **Call shape [`pdfioContentSetStrokeColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98951):**

  ```lm2
  document.pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
  ```

  **C implementation:** [pdfio-content.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1053)

  Source: [pdfio-content.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-109) · [LMX adapter: document.lm2:98938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98938) · [pdfio-content.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1055)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_fe6fac3cc55937cb).

  <a id="reading-method-capi_fe6fac3cc55937cb"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L99856)

  **Call shape [`pdfioContentStroke`](../../docs/core_catalog/bindings/document.lm2#L99856):**

  ```lm2
  document.pdf\pdfio\pdfioContentStroke(input_st)
  ```

  <a id="worked-capi_67d88a5d3f4d66eb"></a>
  **LMX example · `pdfioContentStroke`**

  Record the answer from `pdfioContentStroke` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool document.pdf\pdfio\pdfioContentStroke(st)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pdfio-content.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1171)

  Source: [pdfio-content.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-118) · [LMX adapter: document.lm2:99826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99826)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_67d88a5d3f4d66eb).

  <a id="reading-method-capi_67d88a5d3f4d66eb"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L98376)

  **Call shape [`pdfioDictGetRect`](../../docs/core_catalog/bindings/document.lm2#L98376):**

  ```lm2
  document.pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
  ```

  **C implementation:** [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

  Source: [pdfio.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-169) · [LMX adapter: document.lm2:98367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98367) · [pdfio-dict.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_01ea15476b91ddce).

  <a id="reading-method-capi_01ea15476b91ddce"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L98389)

  **Call shape [`pdfioDictSetRect`](../../docs/core_catalog/bindings/document.lm2#L98389):**

  ```lm2
  document.pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
  ```

  **C implementation:** [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

  Source: [pdfio.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-182) · [LMX adapter: document.lm2:98380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98380) · [pdfio-dict.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_6091de99c0c3604e).

  <a id="reading-method-capi_6091de99c0c3604e"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

- [`document.pdf\pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98314)

  Page dictionary helpers...

  **Call shape [`pdfioPageDictAddColorSpace`](../../docs/core_catalog/bindings/document.lm2#L98314):**

  ```lm2
  document.pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
  ```

  **C implementation:** [pdfio-content.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2333)

  Source: [pdfio-content.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-147) · [LMX adapter: document.lm2:98304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98304) · [pdfio-content.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-148) · [LMX adapter: document.lm2:98304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98304)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_0636184d04090281).

  <a id="reading-method-capi_0636184d04090281"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

<a id="purpose-images"></a>
## Images

Create an image from a file or pixel array, attach it to page resources and place it in page coordinates. Image dimensions and displayed page dimensions are separate.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `obj`, `page`, `dict`, `st` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `x`, `y`, `display_width`, `display_height`, `width`, `height` | Coordinates and dimensions in PDF page space. Display_width/display_height specifies image placement size separately from its pixel dimensions. |
| `data`, `interpolate`, `len`, `color_data`, `w`, `h`, `width`, `height` | Source pixels with dimensions/channel count or an image file. Alpha describes transparency; interpolate selects interpolation when scaling. |

- [`document.pdf\pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L97416)

  Add image data as an image to the document. Image data must be one of: JPEG, PNG, PPM or BMP formats

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_image_data`](../../docs/core_catalog/bindings/document.lm2#L97416):**

  ```lm2
  document.pdf\pdfgen\pdf_add_image_data(input_pdf input_page input_x input_y input_display_width input_display_height input_data input_len)
  ```

  **C implementation:** [pdfgen.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2803)

  Source: [pdfgen.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-524) · [LMX adapter: document.lm2:97398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97398) · [pdfgen.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-537) · [LMX adapter: document.lm2:97398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97398)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_36152f0243ee3de4).

  <a id="reading-method-capi_36152f0243ee3de4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L97508)

  Add an image file as an image to the document. Support image formats: JPEG, PNG, BMP & PPM

  **Result:** < 0 on failure, >= 0 on success

  **Call shape [`pdf_add_image_file`](../../docs/core_catalog/bindings/document.lm2#L97508):**

  ```lm2
  document.pdf\pdfgen\pdf_add_image_file(input_pdf input_page input_x input_y input_display_width input_display_height input_image_filename)
  ```

  **C implementation:** [pdfgen.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-2829)

  Source: [pdfgen.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-558) · [LMX adapter: document.lm2:97492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97492) · [pdfgen.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-570) · [LMX adapter: document.lm2:97492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97492)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_6f284dd1c94adb4f).

  <a id="reading-method-capi_6f284dd1c94adb4f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L98993)

  **Call shape [`pdfioContentDrawImage`](../../docs/core_catalog/bindings/document.lm2#L98993):**

  ```lm2
  document.pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
  ```

  **C implementation:** [pdfio-content.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-545)

  Source: [pdfio-content.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-74) · [LMX adapter: document.lm2:98981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98981) · [pdfio-content.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-551)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_f804db2d77f5232a).

  <a id="reading-method-capi_f804db2d77f5232a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98617)

  **Call shape [`pdfioFileCreateImageObjFromData`](../../docs/core_catalog/bindings/document.lm2#L98617):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
  ```

  **C implementation:** [pdfio-content.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2076)

  Source: [pdfio-content.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-139) · [LMX adapter: document.lm2:98601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98601) · [pdfio-content.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2083)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_bcd8ecace4475d34).

  <a id="reading-method-capi_bcd8ecace4475d34"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98554)

  **Call shape [`pdfioFileCreateImageObjFromFile`](../../docs/core_catalog/bindings/document.lm2#L98554):**

  ```lm2
  document.pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
  ```

  **C implementation:** [pdfio-content.c:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2141)

  Source: [pdfio-content.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-140) · [LMX adapter: document.lm2:98545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98545) · [pdfio-content.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2143)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a680ea7c40fe031f).

  <a id="reading-method-capi_a680ea7c40fe031f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L99793)

  Image object helpers...

  **Call shape [`pdfioImageGetBytesPerLine`](../../docs/core_catalog/bindings/document.lm2#L99793):**

  ```lm2
  document.pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
  ```

  <a id="worked-capi_663a1ea8da87e7af"></a>
  **LMX example · `pdfioImageGetBytesPerLine`**

  Compare the result of `pdfioImageGetBytesPerLine` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.pdf\pdfio\pdfioImageGetBytesPerLine(obj)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pdfio-content.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2221)

  Source: [pdfio-content.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-142) · [LMX adapter: document.lm2:99787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99787) · [pdfio-content.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-143) · [LMX adapter: document.lm2:99787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99787)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_663a1ea8da87e7af).

  <a id="reading-method-capi_663a1ea8da87e7af"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L99751)

  **Call shape [`pdfioImageGetHeight`](../../docs/core_catalog/bindings/document.lm2#L99751):**

  ```lm2
  document.pdf\pdfio\pdfioImageGetHeight(input_obj)
  ```

  **C implementation:** [pdfio-content.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2293)

  Source: [pdfio-content.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-144) · [LMX adapter: document.lm2:99746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99746)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_e08c9a4261551b90).

  <a id="reading-method-capi_e08c9a4261551b90"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99756)

  **Call shape [`pdfioImageGetWidth`](../../docs/core_catalog/bindings/document.lm2#L99756):**

  ```lm2
  document.pdf\pdfio\pdfioImageGetWidth(input_obj)
  ```

  **C implementation:** [pdfio-content.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2307)

  Source: [pdfio-content.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-145) · [LMX adapter: document.lm2:99746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-99746)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a8bfb63f2398818a).

  <a id="reading-method-capi_a8bfb63f2398818a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`document.pdf\pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L98362)

  **Call shape [`pdfioPageDictAddImage`](../../docs/core_catalog/bindings/document.lm2#L98362):**

  ```lm2
  document.pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
  ```

  **C implementation:** [pdfio-content.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2422)

  Source: [pdfio-content.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-150) · [LMX adapter: document.lm2:98346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-98346) · [pdfio-content.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2423)

  [Full method reference](../../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#method-capi_a7de139d690938e1).

  <a id="reading-method-capi_a7de139d690938e1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="purpose-links"></a>
## Links, annotations and navigation

A bookmark connects a label to a document location and can belong to a bookmark hierarchy. It defines navigation independently of page graphics.

| Arguments | Meaning and use |
| --- | --- |
| `pdf`, `page` | A document, page, PDF object, dictionary/array, content stream or font. These objects are created in the corresponding document context. |
| `parent`, `name`, `page` | Parent bookmark, caption and target page. Parent determines the new entry’s place in the navigation tree. |

- [`document.pdf\pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L97606)

  Add a bookmark to the document

  **Result:** < 0 on failure, new bookmark id on success

  **Call shape [`pdf_add_bookmark`](../../docs/core_catalog/bindings/document.lm2#L97606):**

  ```lm2
  document.pdf\pdfgen\pdf_add_bookmark(input_pdf input_page input_parent input_name)
  ```

  <a id="worked-capi_03b8acb9845478f8"></a>
  **LMX example · `pdf_add_bookmark`**

  Compare the result of `pdf_add_bookmark` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document.pdf\pdfgen\pdf_add_bookmark(pdf page parent name)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pdfgen.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.c&lang=en#line-1179)

  Source: [pdfgen.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-486) · [LMX adapter: document.lm2:97592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97592) · [pdfgen.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfgen%2Fpdfgen.h&lang=en#line-496) · [LMX adapter: document.lm2:97592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-97592)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_pdfgen.md#method-capi_03b8acb9845478f8).

  <a id="reading-method-capi_03b8acb9845478f8"></a>

  [Explore: How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en)

[All operator groups](../operators.en.md)
