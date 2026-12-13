# Streaming input

Streaming input — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107358) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-read"></a>
## Streaming input

TextReader advances through XML nodes. Check Read's result before inspecting node type, name, value and attributes; reader state determines which data is available.

### Creating and releasing readers

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `doc`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `options`, `URL`, `URI`, `filename`, `fd`, `buffer`, `size` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `ioread`, `ioclose`, `ioctx` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\xml\xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L120080)

  Deallocate all the resources associated to the reader

  **Call shape [`xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L120080):**

  ```lm2
  document\xml\libxml2\xmlFreeTextReader(input_reader)
  ```

  **C implementation:** [xmlreader.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2125)

  Source: [xmlreader.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2119) · [xmlreader.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-129) · [LMX adapter: document.lm2:120075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120075)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e7410fff910c914).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L114393)

  Constructors & Destructor

  **Result:** the new xmlTextReader or NULL in case of error

  **Call shape [`xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L114393):**

  ```lm2
  document\xml\libxml2\xmlNewTextReader(input_input input_URI)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an xmlTextReader structure fed with `input`

  </details>

  **C implementation:** [xmlreader.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1986)

  Source: [xmlreader.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1978) · [xmlreader.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-119) · [LMX adapter: document.lm2:114384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_88a339aa081b6267).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L107848)

  Create an xmlTextReader structure fed with the resource at `URI`

  **Result:** the new xmlTextReader or NULL in case of error

  **Call shape [`xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L107848):**

  ```lm2
  document\xml\libxml2\xmlNewTextReaderFilename(input_URI)
  ```

  <a id="worked-capi_d6b3f3e2af6285fa"></a>
  **LMX example · `xmlNewTextReaderFilename`**

  Save the address returned by `xmlNewTextReaderFilename` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlTextReader: address := document\xml\libxml2\xmlNewTextReaderFilename(URI)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xmlreader.c:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2084)

  Source: [xmlreader.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2077) · [xmlreader.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-126) · [LMX adapter: document.lm2:107841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d6b3f3e2af6285fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L109884)

  Create an xmltextReader for an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption.

  **Result:** the new reader or NULL in case of error.

  **Call shape [`xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L109884):**

  ```lm2
  document\xml\libxml2\xmlReaderForDoc(input_cur input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:4995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4995)

  Source: [xmlreader.c:4984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4984) · [xmlreader.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-342) · [LMX adapter: document.lm2:109871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109871)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1edad4c3f53f728).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L109006)

  Create an xmltextReader for an XML from a file descriptor. The parsing flags `options` are a combination of xmlParserOption. NOTE that the file descriptor will not be closed when the reader is closed or reset.

  **Result:** the new reader or NULL in case of error.

  **Call shape [`xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L109006):**

  ```lm2
  document\xml\libxml2\xmlReaderForFd(input_fd input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5080)

  Source: [xmlreader.c:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5067) · [xmlreader.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-357) · [LMX adapter: document.lm2:108993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108993)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef941b6db6acb054).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L108387)

  parse an XML file from the filesystem or the network. The parsing flags `options` are a combination of xmlParserOption.

  **Result:** the new reader or NULL in case of error.

  **Call shape [`xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L108387):**

  ```lm2
  document\xml\libxml2\xmlReaderForFile(input_filename input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5018)

  Source: [xmlreader.c:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5008) · [xmlreader.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-347) · [LMX adapter: document.lm2:108376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1ed63a5227a508fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L116668)

  Create an xmltextReader for an XML document from I/O functions and source. The parsing flags `options` are a combination of xmlParserOption.

  **Result:** the new reader or NULL in case of error.

  **Call shape [`xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L116668):**

  ```lm2
  document\xml\libxml2\xmlReaderForIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5132)

  Source: [xmlreader.c:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5119) · [xmlreader.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-362) · [LMX adapter: document.lm2:116651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1eba95c338a30ff7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L108635)

  Create an xmltextReader for an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption.

  **Result:** the new reader or NULL in case of error.

  **Call shape [`xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L108635):**

  ```lm2
  document\xml\libxml2\xmlReaderForMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5044)

  Source: [xmlreader.c:5032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5032) · [xmlreader.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-351) · [LMX adapter: document.lm2:108620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f54055b488bfc773).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L115214)

  Setup an xmltextReader to parse an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L115214):**

  ```lm2
  document\xml\libxml2\xmlReaderNewDoc(input_reader input_cur input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5217)

  Source: [xmlreader.c:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5204) · [xmlreader.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-373) · [LMX adapter: document.lm2:115199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91b908f5d7c1c85b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L115123)

  Setup an xmltextReader to parse an XML from a file descriptor. NOTE that the file descriptor will not be closed when the reader is closed or reset. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L115123):**

  ```lm2
  document\xml\libxml2\xmlReaderNewFd(input_reader input_fd input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5335)

  Source: [xmlreader.c:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5320) · [xmlreader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-391) · [LMX adapter: document.lm2:115107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d0201093a53c5f44).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L115038)

  parse an XML file from the filesystem or the network. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L115038):**

  ```lm2
  document\xml\libxml2\xmlReaderNewFile(input_reader input_filename input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5245)

  Source: [xmlreader.c:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5233) · [xmlreader.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-379) · [LMX adapter: document.lm2:115025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115025)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_49410affdd6818b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L115410)

  Setup an xmltextReader to parse an XML document from I/O functions and source. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L115410):**

  ```lm2
  document\xml\libxml2\xmlReaderNewIO(input_reader input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5383)

  Source: [xmlreader.c:5367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5367) · [xmlreader.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-397) · [LMX adapter: document.lm2:115391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3fe82867db76ea13).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L115060)

  Setup an xmltextReader to parse an XML in-memory document. The parsing flags `options` are a combination of xmlParserOption. This reuses the existing `reader` xmlTextReader.

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L115060):**

  ```lm2
  document\xml\libxml2\xmlReaderNewMemory(input_reader input_buffer input_size input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5302)

  Source: [xmlreader.c:5288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5288) · [xmlreader.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-384) · [LMX adapter: document.lm2:115043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115043)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d846a84176ef24a7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L115275)

  Setup an xmltextReader to parse a preparsed XML document. This reuses the existing `reader` xmlTextReader.

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L115275):**

  ```lm2
  document\xml\libxml2\xmlReaderNewWalker(input_reader input_doc)
  ```

  **C implementation:** [xmlreader.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5171)

  Source: [xmlreader.c:5162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-5162) · [xmlreader.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-370) · [LMX adapter: document.lm2:115266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_323eac7b082151e2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L118339)

  New more complete APIs for simpler creation and reuse of readers

  **Result:** the new reader or NULL in case of error.

  **Call shape [`xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L118339):**

  ```lm2
  document\xml\libxml2\xmlReaderWalker(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an xmltextReader for a preparsed document.

  </details>

  **C implementation:** [xmlreader.c:4958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4958)

  Source: [xmlreader.c:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4951) · [xmlreader.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-336) · [LMX adapter: document.lm2:118332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118332)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e38bf0039b1bebb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L119697)

  Methods of the XmlTextReader

  **Result:** 0 or -1 in case of error

  **Call shape [`xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L119697):**

  ```lm2
  document\xml\libxml2\xmlTextReaderClose(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This method releases any resources allocated by the current instance
  changes the state to Closed and close any underlying input.

  </details>

  **C implementation:** [xmlreader.c:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2201)

  Source: [xmlreader.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2193) · [xmlreader.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-221) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5b4c7399e71b84c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L115294)

  Setup an XML reader with new options

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L115294):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetup(input_reader input_input input_URL input_encoding input_options)
  ```

  **C implementation:** [xmlreader.c:4714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4714)

  Source: [xmlreader.c:4702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4702) · [xmlreader.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-132) · [LMX adapter: document.lm2:115280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115280)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25f6c03cc375be73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Advancing and attributes

| Arguments | Meaning and use |
| --- | --- |
| `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `no`, `localName`, `namespaceURI`, `prefix` | An attribute name/number to which the reader moves. LocalName with namespaceURI selects a namespace-qualified name. |

- [`document\xml\xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L120051)

  Reads the contents of the current node and the full subtree. It then makes the subtree available until the next #xmlTextReaderRead call

  **Result:** a node pointer valid until the next #xmlTextReaderRead call
  or NULL in case of error.

  **Call shape [`xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L120051):**

  ```lm2
  document\xml\libxml2\xmlTextReaderExpand(input_reader)
  ```

  **C implementation:** [xmlreader.c:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1572)

  Source: [xmlreader.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1563) · [xmlreader.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-292) · [LMX adapter: document.lm2:120035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120035)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8d5098df835f79bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L115166)

  Provides the value of the attribute with the specified qualified name.

  **Result:** a string containing the value of the specified attribute, or NULL
  in case of error. The string must be deallocated by the caller.

  **Call shape [`xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L115166):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttribute(input_reader input_name)
  ```

  **C implementation:** [xmlreader.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2298)

  Source: [xmlreader.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2289) · [xmlreader.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-230) · [LMX adapter: document.lm2:115156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f806453596c53e4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115089)

  Provides the value of the attribute with the specified index relative to the containing element.

  **Result:** a string containing the value of the specified attribute, or NULL
  in case of error. The string must be deallocated by the caller.

  **Call shape [`xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115089):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttributeNo(input_reader input_no)
  ```

  <a id="worked-capi_a7e85d34830d023b"></a>
  **LMX example · `xmlTextReaderGetAttributeNo`**

  Save the address returned by `xmlTextReaderGetAttributeNo` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlChar: address := document\xml\libxml2\xmlTextReaderGetAttributeNo(reader no)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xmlreader.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2248)

  Source: [xmlreader.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2238) · [xmlreader.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-227) · [LMX adapter: document.lm2:115079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115079)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7e85d34830d023b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115244)

  Provides the value of the specified attribute

  **Result:** a string containing the value of the specified attribute, or NULL
  in case of error. The string must be deallocated by the caller.

  **Call shape [`xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115244):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetAttributeNs(input_reader input_localName input_namespaceURI)
  ```

  **C implementation:** [xmlreader.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2382)

  Source: [xmlreader.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2372) · [xmlreader.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-233) · [LMX adapter: document.lm2:115233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c59bf944216391a7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L115181)

  Resolves a namespace prefix in the scope of the current element.

  **Result:** a string containing the namespace URI to which the prefix maps
  or NULL in case of error. The string must be deallocated by the caller.

  **Call shape [`xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L115181):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLookupNamespace(input_reader input_prefix)
  ```

  **C implementation:** [xmlreader.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2481)

  Source: [xmlreader.c:2471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2471) · [xmlreader.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-239) · [LMX adapter: document.lm2:115170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_78075006ac214076).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L115152)

  Moves the position of the current instance to the attribute with the specified qualified name.

  **Result:** 1 in case of success, -1 in case of error, 0 if not found

  **Call shape [`xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L115152):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttribute(input_reader input_name)
  ```

  **C implementation:** [xmlreader.c:2557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2557)

  Source: [xmlreader.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2548) · [xmlreader.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-245) · [LMX adapter: document.lm2:115143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3dee406c753d98b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115075)

  Moves the position of the current instance to the attribute with the specified index relative to the containing element.

  **Result:** 1 in case of success, -1 in case of error, 0 if not found

  **Call shape [`xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L115075):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttributeNo(input_reader input_no)
  ```

  **C implementation:** [xmlreader.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2510)

  Source: [xmlreader.c:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2500) · [xmlreader.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-242) · [LMX adapter: document.lm2:115065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115065)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a5b7cc2eac63e33d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115229)

  Moves the position of the current instance to the attribute with the specified local name and namespace URI.

  **Result:** 1 in case of success, -1 in case of error, 0 if not found

  **Call shape [`xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115229):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToAttributeNs(input_reader input_localName input_namespaceURI)
  ```

  **C implementation:** [xmlreader.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2659)

  Source: [xmlreader.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2649) · [xmlreader.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-248) · [LMX adapter: document.lm2:115219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8ea340ea34b580e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L119768)

  Moves the position of the current instance to the node that contains the current Attribute node.

  **Result:** 1 in case of success, -1 in case of error, 0 if not moved

  **Call shape [`xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L119768):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToElement(input_reader)
  ```

  **C implementation:** [xmlreader.c:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2780)

  Source: [xmlreader.c:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2772) · [xmlreader.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-256) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d17550dd130dbc28).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L119775)

  Moves the position of the current instance to the first attribute associated with the current node.

  **Result:** 1 in case of success, -1 in case of error, 0 if not found

  **Call shape [`xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L119775):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToFirstAttribute(input_reader)
  ```

  **C implementation:** [xmlreader.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2716)

  Source: [xmlreader.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2708) · [xmlreader.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-252) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fedd7d595765c89a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L119782)

  Moves the position of the current instance to the next attribute associated with the current node.

  **Result:** 1 in case of success, -1 in case of error, 0 if not found

  **Call shape [`xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L119782):**

  ```lm2
  document\xml\libxml2\xmlTextReaderMoveToNextAttribute(input_reader)
  ```

  **C implementation:** [xmlreader.c:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2743)

  Source: [xmlreader.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2735) · [xmlreader.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-254) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8a35d874e6197ce9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L119789)

  Skip to the node following the current one in document order while avoiding the subtree if any.

  **Result:** 1 if the node was read successfully, 0 if there is no more
  nodes to read, or -1 in case of error

  **Call shape [`xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L119789):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNext(input_reader)
  ```

  **C implementation:** [xmlreader.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1593)

  Source: [xmlreader.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1584) · [xmlreader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-294) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a57d091e77fc9b74).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L119797)

  Skip to the node following the current one in document order while avoiding the subtree if any. Currently implemented only for Readers built on a document

  **Result:** 1 if the node was read successfully, 0 if there is no more
  nodes to read, or -1 in case of error

  **Call shape [`xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L119797):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNextSibling(input_reader)
  ```

  **C implementation:** [xmlreader.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1950)

  Source: [xmlreader.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1940) · [xmlreader.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-296) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09fc17550b104249).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L120059)

  This tells the XML Reader to preserve the current node. The caller must also use #xmlTextReaderCurrentDoc to keep an handle on the resulting document once parsing has finished

  **Result:** the xmlNode or NULL in case of error.

  **Call shape [`xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L120059):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreserve(input_reader)
  ```

  **C implementation:** [xmlreader.c:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3814)

  Source: [xmlreader.c:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3805) · [xmlreader.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-282) · [LMX adapter: document.lm2:120035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120035)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_956c28d9fc1e1f6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L119828)

  Iterators

  **Result:** 1 if the node was read successfully, 0 if there is no more
  nodes to read, or -1 in case of error

  **Call shape [`xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L119828):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRead(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Moves the position of the current instance to the next node in
  the stream, exposing its properties.

  </details>

  **C implementation:** [xmlreader.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1200)

  Source: [xmlreader.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1191) · [xmlreader.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-141) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76f684a29495d9ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Current-node information

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `schema` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `f`, `arg`, `prop`, `locator`, `schema`, `value`, `loader`, `data` | Reader property/value, validation schema or error/loading callback with state. Locator describes the current message’s location. |

- [`document\xml\xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L119690)

  Attributes of the node

  **Result:** 0 i no attributes, -1 in case of error or the attribute count

  **Call shape [`xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L119690):**

  ```lm2
  document\xml\libxml2\xmlTextReaderAttributeCount(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Provides the number of attributes of the current node

  </details>

  **C implementation:** [xmlreader.c:2883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2883)

  Source: [xmlreader.c:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2876) · [xmlreader.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-160) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_82baaa171b91d3cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119952)

  use the Const version of the routine for better performance and simpler code

  **Result:** the base URI or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119952):**

  ```lm2
  document\xml\libxml2\xmlTextReaderBaseUri(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The base URI of the node.

  </details>

  **C implementation:** [xmlreader.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3326)

  Source: [xmlreader.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3318) · [xmlreader.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-202) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_837f6c2b80dcbe10).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L119862)

  Index lookup

  **Result:** the index in bytes from the beginning of the entity or -1
  in case the index could not be computed.

  **Call shape [`xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L119862):**

  ```lm2
  document\xml\libxml2\xmlTextReaderByteConsumed(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function provides the current index of the parser used
  by the reader, relative to the start of the current entity.
  This function actually just wraps a call to #xmlByteConsumed
  for the parser context associated with the reader.
  See #xmlByteConsumed for more information.

  deprecated: The returned value is mostly random and useless.
  It reflects the parser reading ahead and is in no way related to
  the current node.

  </details>

  **C implementation:** [xmlreader.c:4939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4939)

  Source: [xmlreader.c:4923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4923) · [xmlreader.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-330) · [LMX adapter: document.lm2:119855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ffd9df273cde2d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119873)

  The base URI of the node.

  **Result:** the base URI or NULL if not available, the string
  will be deallocated with the reader

  **Call shape [`xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L119873):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstBaseUri(input_reader)
  ```

  **C implementation:** [xmlreader.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3347)

  Source: [xmlreader.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3339) · [xmlreader.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-185) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4db3d1452160de76).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L119881)

  Determine the encoding of the document being read.

  **Result:** a string containing the encoding of the document or NULL in
  case of error.  The string is deallocated with the reader.

  **Call shape [`xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L119881):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstEncoding(input_reader)
  ```

  **C implementation:** [xmlreader.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2856)

  Source: [xmlreader.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2848) · [xmlreader.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-260) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f59c547045ff0ba7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L119888)

  The local name of the node.

  **Result:** the local name or NULL if not available, the
  string will be deallocated with the reader.

  **Call shape [`xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L119888):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstLocalName(input_reader)
  ```

  **C implementation:** [xmlreader.c:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3051)

  Source: [xmlreader.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3043) · [xmlreader.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-187) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_994cd36cb74a47bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L119895)

  The qualified name of the node, equal to Prefix :LocalName.

  **Result:** the local name or NULL if not available, the string is
  deallocated with the reader.

  **Call shape [`xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L119895):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstName(input_reader)
  ```

  **C implementation:** [xmlreader.c:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3151)

  Source: [xmlreader.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3143) · [xmlreader.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-189) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45adf1f1e737b460).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119902)

  The URI defining the namespace associated with the node.

  **Result:** the namespace URI or NULL if not available, the string
  will be deallocated with the reader

  **Call shape [`xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119902):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstNamespaceUri(input_reader)
  ```

  **C implementation:** [xmlreader.c:3300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3300)

  Source: [xmlreader.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3292) · [xmlreader.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-191) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8c42bb590d20cfa9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L119909)

  A shorthand reference to the namespace associated with the node.

  **Result:** the prefix or NULL if not available, the string is deallocated
  with the reader.

  **Call shape [`xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L119909):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstPrefix(input_reader)
  ```

  **C implementation:** [xmlreader.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3244)

  Source: [xmlreader.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3236) · [xmlreader.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-193) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e019f36413dc046).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L115194)

  Get an interned string from the reader, allows for example to speedup string name comparisons

  **Result:** an interned copy of the string or NULL in case of error. The
  string will be deallocated with the reader.

  **Call shape [`xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L115194):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstString(input_reader input_str)
  ```

  **C implementation:** [xmlreader.c:3627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3627)

  Source: [xmlreader.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3617) · [xmlreader.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-197) · [LMX adapter: document.lm2:115185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a1b72a1edb8ee1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L119916)

  Provides the text value of the node if present

  **Result:** the string or NULL if not available. The result will be
  deallocated on the next Read() operation.

  **Call shape [`xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L119916):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstValue(input_reader)
  ```

  **C implementation:** [xmlreader.c:3498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3498)

  Source: [xmlreader.c:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3490) · [xmlreader.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-200) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_082d391cad7c52a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L119923)

  The xml:lang scope within which the node resides.

  **Result:** the xml:lang value or NULL if none exists.

  **Call shape [`xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L119923):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstXmlLang(input_reader)
  ```

  **C implementation:** [xmlreader.c:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3601)

  Source: [xmlreader.c:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3594) · [xmlreader.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-195) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e72b8bbfa85e69c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L119931)

  Determine the XML version of the document being read.

  **Result:** a string containing the XML version of the document or NULL
  in case of error.  The string is deallocated with the reader.

  **Call shape [`xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L119931):**

  ```lm2
  document\xml\libxml2\xmlTextReaderConstXmlVersion(input_reader)
  ```

  **C implementation:** [xmlreader.c:4405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4405)

  Source: [xmlreader.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4397) · [xmlreader.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-325) · [LMX adapter: document.lm2:119866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b17ff4cc93ae8d7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L120031)

  Hacking interface allowing to get the xmlDoc corresponding to the current document being accessed by the xmlTextReader. NOTE: as a result of this call, the reader will not destroy the associated XML document and calling #xmlFreeDoc on the result is needed once the reader parsing has finished.

  **Result:** the xmlDoc or NULL in case of error.

  **Call shape [`xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L120031):**

  ```lm2
  document\xml\libxml2\xmlTextReaderCurrentDoc(input_reader)
  ```

  **C implementation:** [xmlreader.c:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3897)

  Source: [xmlreader.c:3886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3886) · [xmlreader.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-290) · [LMX adapter: document.lm2:120022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120022)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_821bbd98714ba217).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L120043)

  Hacking interface allowing to get the xmlNode corresponding to the current node being accessed by the xmlTextReader. This is dangerous because the underlying node may be destroyed on the next Reads.

  **Result:** the xmlNode or NULL in case of error.

  **Call shape [`xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L120043):**

  ```lm2
  document\xml\libxml2\xmlTextReaderCurrentNode(input_reader)
  ```

  **C implementation:** [xmlreader.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3796)

  Source: [xmlreader.c:3787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3787) · [xmlreader.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-273) · [LMX adapter: document.lm2:120035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120035)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_65dab8a5b2b43da6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L119704)

  The depth of the node in the tree.

  **Result:** the depth or -1 in case of error

  **Call shape [`xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L119704):**

  ```lm2
  document\xml\libxml2\xmlTextReaderDepth(input_reader)
  ```

  **C implementation:** [xmlreader.c:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3371)

  Source: [xmlreader.c:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3364) · [xmlreader.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-166) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e302e81f89f6002b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115374)

  Retrieve the error callback function and user argument.

  **Call shape [`xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115374):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetErrorHandler(input_reader input_f input_arg)
  ```

  **C implementation:** [xmlreader.c:4642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4642)

  Source: [xmlreader.c:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4634) · [xmlreader.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-434) · [LMX adapter: document.lm2:115365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115365)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0644a8d8e81f2ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L119941)

  **Result:** the last error.

  **Call shape [`xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L119941):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetLastError(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [xmlreader.c:4916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4916)

  Source: [xmlreader.c:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4909) · [xmlreader.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-139) · [LMX adapter: document.lm2:119935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119935)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_48fbfb3da009c150).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L119711)

  Provide the column number of the current parsing point.

  **Result:** an int or 0 if not available

  **Call shape [`xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L119711):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserColumnNumber(input_reader)
  ```

  **C implementation:** [xmlreader.c:3778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3778)

  Source: [xmlreader.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3771) · [xmlreader.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-279) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ff9cf5db2a82465).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L119718)

  Provide the line number of the current parsing point.

  **Result:** an int or 0 if not available

  **Call shape [`xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L119718):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserLineNumber(input_reader)
  ```

  <a id="worked-capi_794e953ea96b69f6"></a>
  **LMX example · `xmlTextReaderGetParserLineNumber`**

  Compare the result of `xmlTextReaderGetParserLineNumber` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := document\xml\libxml2\xmlTextReaderGetParserLineNumber(reader)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [xmlreader.c:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3762)

  Source: [xmlreader.c:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3755) · [xmlreader.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-276) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_794e953ea96b69f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115102)

  Read the parser internal property.

  **Result:** the value, usually 0 or 1, or -1 in case of error.

  **Call shape [`xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115102):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetParserProp(input_reader input_prop)
  ```

  **C implementation:** [xmlreader.c:3729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3729)

  Source: [xmlreader.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3721) · [xmlreader.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-270) · [LMX adapter: document.lm2:115093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115093)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5543c380826aa8f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L120071)

  Method to get the remainder of the buffered XML. this method stops the parser, set its state to End Of File and return the input stream with what is left that the parser did not use.

  **Result:** the xmlParserInputBuffer attached to the XML or NULL
  in case of error.

  **Call shape [`xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L120071):**

  ```lm2
  document\xml\libxml2\xmlTextReaderGetRemainder(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The implementation is not good, the parser certainly progressed past
  what's left in reader->input, and there is an allocation problem. Best
  would be to rewrite it differently.

  </details>

  **C implementation:** [xmlreader.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2436)

  Source: [xmlreader.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2422) · [xmlreader.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-237) · [LMX adapter: document.lm2:120063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fc02e5a5525c223).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L119725)

  Whether the node has attributes.

  **Result:** 1 if true, 0 if false, and -1 in case or error

  **Call shape [`xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L119725):**

  ```lm2
  document\xml\libxml2\xmlTextReaderHasAttributes(input_reader)
  ```

  **C implementation:** [xmlreader.c:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3393)

  Source: [xmlreader.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3386) · [xmlreader.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-168) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8b5dcb7ddcf25e4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L119732)

  Whether the node can have a text value.

  **Result:** 1 if true, 0 if false, and -1 in case or error

  **Call shape [`xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L119732):**

  ```lm2
  document\xml\libxml2\xmlTextReaderHasValue(input_reader)
  ```

  **C implementation:** [xmlreader.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3418)

  Source: [xmlreader.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3411) · [xmlreader.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-170) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_572ba5c51965c5b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L119739)

  Whether an Attribute node was generated from the default value defined in the DTD or schema.

  **Result:** 0 if not defaulted, 1 if defaulted, and -1 in case of error

  **Call shape [`xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L119739):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsDefault(input_reader)
  ```

  **C implementation:** [xmlreader.c:3558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3558)

  Source: [xmlreader.c:3550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3550) · [xmlreader.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-172) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1965fbfe2a70fe7a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L119746)

  Check if the current node is empty

  **Result:** 1 if empty, 0 if not and -1 in case of error

  **Call shape [`xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L119746):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsEmptyElement(input_reader)
  ```

  **C implementation:** [xmlreader.c:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2994)

  Source: [xmlreader.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2987) · [xmlreader.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-174) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6de7d4d9ccede08).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L119754)

  Determine whether the current node is a namespace declaration rather than a regular attribute.

  **Result:** 1 if the current node is a namespace declaration, 0 if it
  is a regular attribute or other type of node, or -1 in case of
  error.

  **Call shape [`xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L119754):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsNamespaceDecl(input_reader)
  ```

  **C implementation:** [xmlreader.c:4380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4380)

  Source: [xmlreader.c:4370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4370) · [xmlreader.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-182) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_188048b0ab2ac138).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L119959)

  The local name of the node.

  **Result:** the local name or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L119959):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocalName(input_reader)
  ```

  **C implementation:** [xmlreader.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3022)

  Source: [xmlreader.c:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3014) · [xmlreader.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-209) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37d3c9043bfd6690).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L121842)

  Obtain the base URI for the given locator.

  **Result:** the base URI or NULL in case of error,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L121842):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocatorBaseURI(input_locator)
  ```

  **C implementation:** [xmlreader.c:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4493)

  Source: [xmlreader.c:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4485) · [xmlreader.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-424) · [LMX adapter: document.lm2:121835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121835)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e4ac6bd162875751).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L121831)

  Obtain the line number for the given locator.

  **Result:** the line number or -1 in case of error.

  **Call shape [`xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L121831):**

  ```lm2
  document\xml\libxml2\xmlTextReaderLocatorLineNumber(input_locator)
  ```

  **C implementation:** [xmlreader.c:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4458)

  Source: [xmlreader.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4451) · [xmlreader.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-422) · [LMX adapter: document.lm2:121824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121824)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c94ac256363115f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L119966)

  The qualified name of the node, equal to Prefix :LocalName.

  **Result:** the local name or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L119966):**

  ```lm2
  document\xml\libxml2\xmlTextReaderName(input_reader)
  ```

  **C implementation:** [xmlreader.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3080)

  Source: [xmlreader.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3072) · [xmlreader.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-211) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71e15eb09d5d0c29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119973)

  The URI defining the namespace associated with the node.

  **Result:** the namespace URI or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L119973):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNamespaceUri(input_reader)
  ```

  **C implementation:** [xmlreader.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3274)

  Source: [xmlreader.c:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3266) · [xmlreader.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-213) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f0b199f66e47e221).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L119805)

  Get the node type of the current node Reference: http://www.gnu.org/software/dotgnu/pnetlib-doc/System/Xml/XmlNodeType.html

  **Result:** the xmlReaderTypes of the current node or -1 in case of error

  **Call shape [`xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L119805):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNodeType(input_reader)
  ```

  **C implementation:** [xmlreader.c:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2927)

  Source: [xmlreader.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2918) · [xmlreader.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-176) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cc9dbacb0efd79aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L119814)

  The value indicating whether to normalize white space and attribute values. Since attribute value and end of line normalizations are a MUST in the XML specification only the value true is accepted. The broken behaviour of accepting out of range character entities like &\#0; is of course not supported either.

  **Result:** 1 or -1 in case of error.

  **Call shape [`xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L119814):**

  ```lm2
  document\xml\libxml2\xmlTextReaderNormalization(input_reader)
  ```

  **C implementation:** [xmlreader.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3644)

  Source: [xmlreader.c:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3633) · [xmlreader.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-258) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d4c9bffb62e94c23).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L119980)

  A shorthand reference to the namespace associated with the node.

  **Result:** the prefix or NULL if not available,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L119980):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPrefix(input_reader)
  ```

  **C implementation:** [xmlreader.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3214)

  Source: [xmlreader.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3206) · [xmlreader.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-215) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e785c28f5a1a4a7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L119821)

  The quotation mark character used to enclose the value of an attribute.

  **Result:** " or ' and -1 in case of error

  **Call shape [`xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L119821):**

  ```lm2
  document\xml\libxml2\xmlTextReaderQuoteChar(input_reader)
  ```

  **C implementation:** [xmlreader.c:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3571)

  Source: [xmlreader.c:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3564) · [xmlreader.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-178) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36dbeadc5fde4f1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L119836)

  Parses an attribute value into one or more Text and EntityReference nodes.

  **Result:** 1 in case of success, 0 if the reader was not positioned on an
  attribute node or all the attribute values have been read, or -1
  in case of error.

  **Call shape [`xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L119836):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadAttributeValue(input_reader)
  ```

  **C implementation:** [xmlreader.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2803)

  Source: [xmlreader.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-2794) · [xmlreader.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-158) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d888c7f193acd9ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L119988)

  Reads the contents of the current node, including child nodes and markup.

  **Result:** a string containing the XML content, or NULL if the current node
  is neither an element nor attribute, or has no child nodes. The
  string must be deallocated by the caller.

  **Call shape [`xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L119988):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadInnerXml(input_reader)
  ```

  **C implementation:** [xmlreader.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1656)

  Source: [xmlreader.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1647) · [xmlreader.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-149) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d81186ad51696860).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L119996)

  Reads the contents of the current node, including child nodes and markup.

  **Result:** a string containing the node and any XML content, or NULL if the
  current node cannot be serialized. The string must be deallocated
  by the caller.

  **Call shape [`xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L119996):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadOuterXml(input_reader)
  ```

  **C implementation:** [xmlreader.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1695)

  Source: [xmlreader.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1686) · [xmlreader.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-152) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea802f0ff28c124a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L119843)

  Gets the read state of the reader.

  **Result:** the state value, or -1 in case of error

  **Call shape [`xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L119843):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadState(input_reader)
  ```

  **C implementation:** [xmlreader.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1557)

  Source: [xmlreader.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1550) · [xmlreader.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-180) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ff90bad5fc2b34c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L120004)

  Reads the contents of an element or a text node as a string.

  **Result:** a string containing the contents of the non-empty Element or
  Text node (including CDATA sections), or NULL if the reader
  is positioned on any other type of node.
  The string must be deallocated by the caller.

  **Call shape [`xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L120004):**

  ```lm2
  document\xml\libxml2\xmlTextReaderReadString(input_reader)
  ```

  **C implementation:** [xmlreader.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1735)

  Source: [xmlreader.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-1725) · [xmlreader.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-156) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_29660bdde63088d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115310)

  Use RelaxNG to validate the document as it is processed. Activation is only possible before the first Read(). if `schema` is NULL, then RelaxNG validation is deactivated. The `schema` should not be freed until the reader is deallocated or its use has been deactivated.

  **Result:** 0 in case the RelaxNG validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115310):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGSetSchema(input_reader input_schema)
  ```

  **C implementation:** [xmlreader.c:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3923)

  Source: [xmlreader.c:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3910) · [xmlreader.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-309) · [LMX adapter: document.lm2:115299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115299)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bff3d6b4f7118ab4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115452)

  Register a callback function that will be called on error and warnings.

  **Call shape [`xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115452):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetErrorHandler(input_reader input_f input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlTextReaderSetStructuredErrorHandler.

  If `f` is NULL, the default error and warning handlers are restored.

  </details>

  **C implementation:** [xmlreader.c:4532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4532)

  Source: [xmlreader.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4520) · [xmlreader.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-426) · [LMX adapter: document.lm2:115443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2dc5796d4ff40c7f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L115386)

  Set the maximum amplification factor. See #xmlCtxtSetMaxAmplification.

  **Call shape [`xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L115386):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetMaxAmplification(input_reader input_maxAmpl)
  ```

  **C implementation:** [xmlreader.c:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4902)

  Source: [xmlreader.c:4895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4895) · [xmlreader.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-136) · [LMX adapter: document.lm2:115379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c8caf40f02c4320).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115138)

  Extensions

  **Result:** 0 if the call was successful, or -1 in case of error

  **Call shape [`xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L115138):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetParserProp(input_reader input_prop input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Change the parser processing behaviour by changing some of its internal
  properties. Note that some properties can only be changed before any
  read has been done.

  </details>

  **C implementation:** [xmlreader.c:3667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3667)

  Source: [xmlreader.c:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3656) · [xmlreader.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-262) · [LMX adapter: document.lm2:115128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c638187005cafcf2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L115424)

  Register a callback function that will be called to load external resources like entities.

  **Call shape [`xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L115424):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetResourceLoader(input_reader input_loader input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [xmlreader.c:4661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4661)

  Source: [xmlreader.c:4651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4651) · [xmlreader.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-439) · [LMX adapter: document.lm2:115415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f7043ddb08c55413).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115343)

  Use XSD Schema to validate the document as it is processed. Activation is only possible before the first Read(). if `schema` is NULL, then Schema validation is deactivated. The `schema` should not be freed until the reader is deallocated or its use has been deactivated.

  **Result:** 0 in case the Schema validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115343):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetSchema(input_reader input_schema)
  ```

  **C implementation:** [xmlreader.c:4030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4030)

  Source: [xmlreader.c:4017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4017) · [xmlreader.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-321) · [LMX adapter: document.lm2:115332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115332)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dde85702bae6b2a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115438)

  xmlTextReaderSetStructuredErrorHandler:

  **Call shape [`xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115438):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSetStructuredErrorHandler(input_reader input_f input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register a callback function that will be called on error and warnings.

  If `f` is NULL, the default error and warning handlers are restored.

  </details>

  **C implementation:** [xmlreader.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4589)

  Source: [xmlreader.c:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4577) · [xmlreader.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-430) · [LMX adapter: document.lm2:115429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7d6bddeb4191631c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L119851)

  Determine the standalone status of the document being read.

  **Result:** 1 if the document was declared to be standalone, 0 if it
  was declared to be not standalone, or -1 if the document did not
  specify its standalone status or in case of error.

  **Call shape [`xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L119851):**

  ```lm2
  document\xml\libxml2\xmlTextReaderStandalone(input_reader)
  ```

  **C implementation:** [xmlreader.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4431)

  Source: [xmlreader.c:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4422) · [xmlreader.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-327) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60159fb48fbc0958).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L120011)

  Provides the text value of the node if present

  **Result:** the string or NULL if not available. The result must be deallocated
  with #xmlFree

  **Call shape [`xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L120011):**

  ```lm2
  document\xml\libxml2\xmlTextReaderValue(input_reader)
  ```

  **C implementation:** [xmlreader.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3451)

  Source: [xmlreader.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3443) · [xmlreader.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-219) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_86c412253caaab7b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L120018)

  The xml:lang scope within which the node resides.

  **Result:** the xml:lang value or NULL if none exists.,
  if non NULL it need to be freed by the caller.

  **Call shape [`xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L120018):**

  ```lm2
  document\xml\libxml2\xmlTextReaderXmlLang(input_reader)
  ```

  **C implementation:** [xmlreader.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3586)

  Source: [xmlreader.c:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3578) · [xmlreader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-217) · [LMX adapter: document.lm2:119945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119945)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a51de87459e8fac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
