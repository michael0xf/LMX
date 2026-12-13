# HTML documents

HTML documents — the Hubbub and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\html`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Hubbub | [Help](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L62837) | Tokenize and build HTML trees incrementally, using parser options and synchronous callbacks. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L63016) | XML parsing, creation and editing, XPath queries and document validation. |

## Contents

- [HTML parsing](#purpose-parsing)
- [HTML output](#purpose-serialization)
- [Tree, elements and properties](#purpose-tree)

<a id="purpose-parsing"></a>
## HTML parsing

Parse HTML as a complete input or through a chunked context. libxml2 builds a tree or invokes SAX handlers; Hubbub exposes its own HTML event stream.

### Creating and configuring parsers

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `filename`, `size`, `enc`, `options`, `buffer`, `chunk`, `encoding` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `user_data`, `userData` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63099)

  Create a parser context to read from a file.

  **Result:** the new parser context or NULL if a memory allocation failed.

  **Call shape [`htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63099):**

  ```lm2
  document\html\libxml2\htmlCreateFileParserCtxt(input_filename input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #htmlNewParserCtxt and #htmlCtxtReadFile.

  A non-NULL encoding overrides encoding declarations in the document.

  Automatic support for ZLIB/Compress compressed document is provided
  by default if found at compile-time.

  </details>

  **C implementation:** [HTMLparser.c:5322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5322)

  Source: [HTMLparser.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5307) · [HTMLparser.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-162) · [LMX adapter: document.lm2:63091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8393bec132e885e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63209)

  Create a parser context for an HTML in-memory document. The input buffer must not contain any terminating null bytes.

  **Result:** the new parser context or NULL

  **Call shape [`htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63209):**

  ```lm2
  document\html\libxml2\htmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #htmlNewParserCtxt and #htmlCtxtReadMemory.

  </details>

  **C implementation:** [HTMLparser.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4681)

  Source: [HTMLparser.c:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4670) · [HTMLparser.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-147) · [LMX adapter: document.lm2:63199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c226153d6de3468).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63526)

  Interfaces for the Push mode.

  **Result:** the new parser context or NULL if a memory allocation
  failed.

  **Call shape [`htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63526):**

  ```lm2
  document\html\libxml2\htmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a parser context for using the HTML parser in push mode.

  </details>

  **C implementation:** [HTMLparser.c:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5218)

  Source: [HTMLparser.c:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5205) · [HTMLparser.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-193) · [LMX adapter: document.lm2:63509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63509)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8af7ab2f6a3d1dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L64001)

  Reset a parser context

  **Call shape [`htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L64001):**

  ```lm2
  document\html\libxml2\htmlCtxtReset(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Same as #xmlCtxtReset.

  </details>

  **C implementation:** [HTMLparser.c:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5491)

  Source: [HTMLparser.c:5483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5483) · [HTMLparser.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-299) · [LMX adapter: document.lm2:63996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9a749a3cfdd86f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L63469)

  Applies the options to the parser context. Unset options are cleared.

  **Result:** 0 in case of success, the set of unknown or unimplemented options
  in case of error.

  **Call shape [`htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L63469):**

  ```lm2
  document\html\libxml2\htmlCtxtSetOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  With older versions, you can use #htmlCtxtUseOptions.

  </details>

  **C implementation:** [HTMLparser.c:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5567)

  Source: [HTMLparser.c:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5553) · [HTMLparser.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-301) · [LMX adapter: document.lm2:63460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54666ed822a6148a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L63477)

  Applies the options to the parser context. The following options are never cleared and can only be enabled:

  **Result:** 0 in case of success, the set of unknown or unimplemented options
  in case of error.

  **Call shape [`htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L63477):**

  ```lm2
  document\html\libxml2\htmlCtxtUseOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #htmlCtxtSetOptions.

  - HTML_PARSE_NODEFDTD
  - HTML_PARSE_NOERROR
  - HTML_PARSE_NOWARNING
  - HTML_PARSE_NOIMPLIED
  - HTML_PARSE_COMPACT
  - HTML_PARSE_HUGE
  - HTML_PARSE_IGNORE_ENC
  - HTML_PARSE_BIG_LINES

  </details>

  **C implementation:** [HTMLparser.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5593)

  Source: [HTMLparser.c:5572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5572) · [HTMLparser.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-304) · [LMX adapter: document.lm2:63460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fc747a640127d44a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L64007)

  Free all the memory used by a parser context. However the parsed document in `ctxt->myDoc` is not freed.

  **Call shape [`htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L64007):**

  ```lm2
  document\html\libxml2\htmlFreeParserCtxt(input_ctxt)
  ```

  **C implementation:** [HTMLparser.c:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4583)

  Source: [HTMLparser.c:4576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4576) · [HTMLparser.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-211) · [LMX adapter: document.lm2:63996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ad7ae0db4d717ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63885)

  Allocate and initialize a new HTML parser context.

  **Result:** the htmlParserCtxt or NULL in case of allocation error

  **Call shape [`htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63885):**

  ```lm2
  document\html\libxml2\htmlNewParserCtxt()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be used to parse HTML documents into DOM trees with
  functions like #xmlCtxtReadFile or #xmlCtxtReadMemory.

  See #htmlCtxtUseOptions for parser options.

  See #xmlCtxtSetErrorHandler for advanced error handling.

  See #htmlNewSAXParserCtxt for custom SAX parsers.

  </details>

  **C implementation:** [HTMLparser.c:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4603)

  Source: [HTMLparser.c:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4588) · [HTMLparser.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-141) · [LMX adapter: document.lm2:63878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63878)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d8fb9ada012a8a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63388)

  Allocate and initialize a new HTML SAX parser context. If `userData` is NULL, the parser context will be passed as user data.

  **Result:** the htmlParserCtxt or NULL in case of allocation error

  **Call shape [`htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63388):**

  ```lm2
  document\html\libxml2\htmlNewSAXParserCtxt(input_sax input_userData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.11.0

  If you want support older versions, it's best to invoke
  #htmlNewParserCtxt and set `ctxt->sax` with struct assignment.

  Also see #htmlNewParserCtxt.

  </details>

  **C implementation:** [HTMLparser.c:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4624)

  Source: [HTMLparser.c:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4608) · [HTMLparser.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-143) · [LMX adapter: document.lm2:63378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63378)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59fef8f394eab9e5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62924)

  Create a hubbub parser

  **Result:** HUBBUB_OK on success,
  HUBBUB_BADPARM on bad parameters,
  HUBBUB_NOMEM on memory exhaustion,
  HUBBUB_BADENCODING if `enc` is unsupported

  **Call shape [`hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62924):**

  ```lm2
  document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
  ```

  **C implementation:** [parser.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-41)

  Source: [parser.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-30) · [parser.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-66) · [LMX adapter: document.lm2:62912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62912)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_86a323297ca71ae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:67 (libhubbub: hubbub_parser_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-67) · [LMX adapter: document.lm2:62912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62912)

- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62998)

  Destroy a hubbub parser

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62998):**

  ```lm2
  document\html\libhubbub\hubbub_parser_destroy(input_parser)
  ```

  <a id="worked-capi_8d1840bcbefef2a3"></a>
  **LMX example · `hubbub_parser_destroy`**

  Collect the inputs of `hubbub_parser_destroy` in one method description.

  ```lm2
  ReadHubbubParserDestroy:
      @document\html\libhubbub\hubbub_parser: parser
      return: document\html\libhubbub\hubbub_error
      run:
          return: document\html\libhubbub\hubbub_parser_destroy(parser)
  ```

  Calling `run` yields a `hubbub_error` value that another method of the same input type can receive.

  **C implementation:** [parser.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-102)

  Source: [parser.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-96) · [parser.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-69) · [LMX adapter: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62984)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_8d1840bcbefef2a3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:70 (libhubbub: hubbub_parser_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-70) · [LMX adapter: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62984)

- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62979)

  Read the document charset

  **Result:** Pointer to charset name (constant; do not free), or NULL if unknown

  **Call shape [`hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62979):**

  ```lm2
  document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
  ```

  **C implementation:** [parser.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-305)

  Source: [parser.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-298) · [parser.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-101) · [LMX adapter: document.lm2:62970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62970)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_e2784a553a9c62f1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:102 (libhubbub: hubbub_parser_read_charset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-102) · [LMX adapter: document.lm2:62970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62970)

- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62965)

  Configure a hubbub parser

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62965):**

  ```lm2
  document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
  ```

  **C implementation:** [parser.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-126)

  Source: [parser.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-118) · [parser.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-72) · [LMX adapter: document.lm2:62954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62954)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_53e6c2b008cdd53d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:73 (libhubbub: hubbub_parser_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-73) · [LMX adapter: document.lm2:62954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62954)

### Parsing documents and chunks

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63504)

  Parse an HTML document and return the resulting document tree.

  **Result:** the resulting document tree or NULL

  **Call shape [`htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63504):**

  ```lm2
  document\html\libxml2\htmlCtxtParseDocument(input_ctxt input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [HTMLparser.c:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5622)

  Source: [HTMLparser.c:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5612) · [HTMLparser.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-334) · [LMX adapter: document.lm2:63495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63495)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11f1ae941b26a5e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63816)

  Parse an HTML in-memory document and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63816):**

  ```lm2
  document\html\libxml2\htmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtUseOptions for details.

  </details>

  **C implementation:** [HTMLparser.c:5850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5850)

  Source: [HTMLparser.c:5837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5837) · [HTMLparser.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-337) · [LMX adapter: document.lm2:63802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63802)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed04e8707b462b55).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63797)

  Parse an HTML from a file descriptor and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63797):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtUseOptions for details.

  NOTE that the file descriptor will not be closed when the
  context is freed or reset.

  </details>

  **C implementation:** [HTMLparser.c:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5950)

  Source: [HTMLparser.c:5934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5934) · [HTMLparser.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-355) · [LMX adapter: document.lm2:63783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63783)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb909daa38e0818c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63757)

  Parse an HTML file from the filesystem, the network or a user-defined resource loader.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63757):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtUseOptions for details.

  </details>

  **C implementation:** [HTMLparser.c:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5882)

  Source: [HTMLparser.c:5869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5869) · [HTMLparser.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-343) · [LMX adapter: document.lm2:63745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63745)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1b903145c34b1de2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63839)

  Parse an HTML document from I/O functions and source and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63839):**

  ```lm2
  document\html\libxml2\htmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtUseOptions for details.

  </details>

  **C implementation:** [HTMLparser.c:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5983)

  Source: [HTMLparser.c:5968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5968) · [HTMLparser.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-361) · [LMX adapter: document.lm2:63821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63821)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_31f4aada4be6f0d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63778)

  Parse an HTML in-memory document and build a tree. The input buffer must not contain any terminating null bytes.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63778):**

  ```lm2
  document\html\libxml2\htmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtUseOptions for details.

  </details>

  **C implementation:** [HTMLparser.c:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5915)

  Source: [HTMLparser.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5900) · [HTMLparser.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-348) · [LMX adapter: document.lm2:63762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e8940987c859ecda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L63455)

  Parse a chunk of memory in push parser mode.

  **Result:** an xmlParserErrors code (0 on success).

  **Call shape [`htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L63455):**

  ```lm2
  document\html\libxml2\htmlParseChunk(input_ctxt input_chunk input_size input_terminate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assumes that the parser context was initialized with
  #htmlCreatePushParserCtxt.

  The last chunk, which will often be empty, must be marked with
  the `terminate` flag. With the default SAX callbacks, the resulting
  document will be available in `ctxt->myDoc`. This pointer will not
  be freed by the library.

  If the document isn't well-formed, `ctxt->myDoc` is set to NULL.

  Since 2.14.0, #xmlCtxtGetDocument can be used to retrieve the
  result document.

  </details>

  **C implementation:** [HTMLparser.c:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5157)

  Source: [HTMLparser.c:5134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5134) · [HTMLparser.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-204) · [LMX adapter: document.lm2:63443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_672df058f269aa56).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63402)

  Parse an HTML in-memory document and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63402):**

  ```lm2
  document\html\libxml2\htmlParseDoc(input_cur input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #htmlReadDoc.

  This function uses deprecated global parser options.

  </details>

  **C implementation:** [HTMLparser.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5302)

  Source: [HTMLparser.c:5289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5289) · [HTMLparser.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-159) · [LMX adapter: document.lm2:63393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81286061657f6dc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63992)

  Parse an HTML document and invoke the SAX handlers. This is useful if you're only interested in custom SAX callbacks. If you want a document tree, use #htmlCtxtParseDocument.

  **Result:** 0, -1 in case of error.

  **Call shape [`htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63992):**

  ```lm2
  document\html\libxml2\htmlParseDocument(input_ctxt)
  ```

  **C implementation:** [HTMLparser.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4397)

  Source: [HTMLparser.c:4388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4388) · [HTMLparser.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-151) · [LMX adapter: document.lm2:63984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad5b75884791da72).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63980)

  This is kept for compatibility with previous code versions

  **Call shape [`htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63980):**

  ```lm2
  document\html\libxml2\htmlParseElement(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [HTMLparser.c:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4307)

  Source: [HTMLparser.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4299) · [HTMLparser.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-138) · [LMX adapter: document.lm2:63974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63974)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1dd78901faf0e1aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L63111)

  Parse an HTML file and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L63111):**

  ```lm2
  document\html\libxml2\htmlParseFile(input_filename input_encoding)
  ```

  <a id="worked-capi_63fb2f2c9da20a24"></a>
  **LMX example · `htmlParseFile`**

  Save the address returned by `htmlParseFile` and check it before accessing the data.

  ```lm2
  @document\html\libxml2\xmlDoc: address := document\html\libxml2\htmlParseFile(filename encoding)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [HTMLparser.c:5401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5401)

  Source: [HTMLparser.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5392) · [HTMLparser.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-171) · [LMX adapter: document.lm2:63103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_63fb2f2c9da20a24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63419)

  Convenience function to parse an HTML document from a zero-terminated string.

  **Result:** the resulting document tree.

  **Call shape [`htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63419):**

  ```lm2
  document\html\libxml2\htmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtReadDoc for details.

  </details>

  **C implementation:** [HTMLparser.c:5666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5666)

  Source: [HTMLparser.c:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5653) · [HTMLparser.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-307) · [LMX adapter: document.lm2:63407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63407)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_87eccb35e77d2c9f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L63294)

  Convenience function to parse an HTML document from a file descriptor.

  **Result:** the resulting document tree

  **Call shape [`htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L63294):**

  ```lm2
  document\html\libxml2\htmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE that the file descriptor will not be closed when the
  context is freed or reset.

  See #htmlCtxtReadFd for details.

  </details>

  **C implementation:** [HTMLparser.c:5778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5778)

  Source: [HTMLparser.c:5762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5762) · [HTMLparser.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-322) · [LMX adapter: document.lm2:63282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63282)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3bd21c478838235).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L63175)

  Convenience function to parse an HTML file from the filesystem, the network or a global user-defined resource loader.

  **Result:** the resulting document tree.

  **Call shape [`htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L63175):**

  ```lm2
  document\html\libxml2\htmlReadFile(input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtReadFile for details.

  </details>

  **C implementation:** [HTMLparser.c:5701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5701)

  Source: [HTMLparser.c:5689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5689) · [HTMLparser.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-312) · [LMX adapter: document.lm2:63164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63164)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34acf63c3ecc1941).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63860)

  Convenience function to parse an HTML document from I/O functions and context.

  **Result:** the resulting document tree

  **Call shape [`htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63860):**

  ```lm2
  document\html\libxml2\htmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtReadIO for details.

  </details>

  **C implementation:** [HTMLparser.c:5814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5814)

  Source: [HTMLparser.c:5799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5799) · [HTMLparser.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-327) · [LMX adapter: document.lm2:63844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63844)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7a3144acdb46a0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63229)

  Convenience function to parse an HTML document from memory. The input buffer must not contain any terminating null bytes.

  **Result:** the resulting document tree

  **Call shape [`htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63229):**

  ```lm2
  document\html\libxml2\htmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #htmlCtxtReadMemory for details.

  </details>

  **C implementation:** [HTMLparser.c:5736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5736)

  Source: [HTMLparser.c:5722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5722) · [HTMLparser.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-316) · [LMX adapter: document.lm2:63214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8de8fd71e53ca73c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63438)

  Parse an HTML in-memory document. If sax is not NULL, use the SAX callbacks to handle parse events. If sax is NULL, fallback to the default DOM behavior and return a tree.

  **Result:** the resulting document tree unless SAX is NULL or the document is
  not well formed.

  **Call shape [`htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L63438):**

  ```lm2
  document\html\libxml2\htmlSAXParseDoc(input_cur input_encoding input_sax input_userData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #htmlNewSAXParserCtxt and #htmlCtxtReadDoc.

  </details>

  **C implementation:** [HTMLparser.c:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5265)

  Source: [HTMLparser.c:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5249) · [HTMLparser.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-154) · [LMX adapter: document.lm2:63424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63424)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4bb4b6c3b7f9c1d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L63194)

  parse an HTML file and build a tree. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree unless SAX is NULL or the document is
  not well formed.

  **Call shape [`htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L63194):**

  ```lm2
  document\html\libxml2\htmlSAXParseFile(input_filename input_encoding input_sax input_userData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #htmlNewSAXParserCtxt and #htmlCtxtReadFile.

  </details>

  **C implementation:** [HTMLparser.c:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5366)

  Source: [HTMLparser.c:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5349) · [HTMLparser.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-166) · [LMX adapter: document.lm2:63180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63180)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7c7622ba7fcaac8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62991)

  Inform the parser that the last chunk of data has been parsed

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62991):**

  ```lm2
  document\html\libhubbub\hubbub_parser_completed(input_parser)
  ```

  **C implementation:** [parser.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-279)

  Source: [parser.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-273) · [parser.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-98) · [LMX adapter: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62984)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_4cd886a8d69706ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:99 (libhubbub: hubbub_parser_completed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-99) · [LMX adapter: document.lm2:62984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62984)

- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62940)

  Insert a chunk of data into a hubbub parser input stream

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62940):**

  ```lm2
  document\html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This data is encoded in the input charset

  Inserts the given data into the input stream ready for parsing but
  does not cause any additional processing of the input. This is
  useful to allow hubbub callbacks to add computed data to the input.

  Insert a chunk of data into a hubbub parser input stream

  Inserts the given data into the input stream ready for parsing but
  does not cause any additional processing of the input. This is
  useful to allow hubbub callbacks to add computed data to the input.

  </details>

  **C implementation:** [parser.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-218)

  Source: [parser.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-206) · [parser.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-82) · [LMX adapter: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62929)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_08a5921e4bfab31c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:96 (libhubbub: hubbub_parser_insert_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-96) · [LMX adapter: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62929)

- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62949)

  This data is encoded in the input charset

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62949):**

  ```lm2
  document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Pass a chunk of data to a hubbub parser for parsing

  </details>

  **C implementation:** [parser.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-235)

  Source: [parser.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-227) · [parser.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-78) · [LMX adapter: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62929)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_23415260c32947c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: parser.h:79 (libhubbub: hubbub_parser_parse_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-79) · [LMX adapter: document.lm2:62929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62929)

  <a id="scenario-more_data_hubbub_chunks"></a>
  **Parse an HTML entity across a chunk boundary**

  Feed HTML in two chunks, splitting the &amp; entity between them. A token callback collects text and counts start and end tags.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libhubbub.lm2"

  HubbubChunks:
      return: int
      run:
          @document\html\libhubbub\hubbub_parser: parser
          document\html\libhubbub\hubbub_parser_optparams: options
          HubbubNative\Tokens: output
          Standard\memset(@output, 0, sizeof(output))
          Standard\assert(document\html\hubbub_parser_create("UTF-8", true, @parser) = HubbubNative\HUBBUB_OK())
          options\token_handler\handler := HubbubNative\tokenCallback()
          options\token_handler\pw := @output
          Standard\assert(document\html\hubbub_parser_setopt(parser, HubbubNative\HUBBUB_PARSER_TOKEN_HANDLER(), @options) = HubbubNative\HUBBUB_OK())
          Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "<p>A&am"), 7) = HubbubNative\HUBBUB_OK())
          Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "p;B</p>"), 7) = HubbubNative\HUBBUB_OK())
          Standard\assert(document\html\hubbub_parser_completed(parser) = HubbubNative\HUBBUB_OK())
          Standard\assert(output\starts = 1 && output\ends = 1 && Standard\strcmp(@output\text[0], "A&B") = 0)
          Standard\assert(document\html\hubbub_parser_destroy(parser) = HubbubNative\HUBBUB_OK())
          Standard\puts("HTML tokens: 1 start, 1 end, text A&B")
          return: 0
  ```

  After explicitly completing the stream, the result is A&B with one start tag and one end tag. The caller owns the result buffer and separately releases parser state.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.lm3&lang=en&ref=main#line-1)

<a id="example-capi_4cd886a8d69706ad"></a>
#### LMX example · `hubbub_parser_completed`

Feed the HTML parser the UTF-8 fragment `<p>LMX</p>`. After the final chunk, signal completion. The token handler records events and returns `HUBBUB_OK`.

```lm2
FinishParagraph:
    @document\html\libhubbub\hubbub_parser: parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_completed(parser)
```

The function returns 0 and the handler receives one end-of-file token. The document can now be finalized.

[`hubbub_parser_completed`](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_4cd886a8d69706ad) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L60) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L88)

**Practical examples**

- [Parse an HTML entity across a chunk boundary](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#scenario-more_data_hubbub_chunks)

### Elements, attributes and character references

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Element/attribute names for HTML-model checks, or text for entity conversion. Inlen/outlen bounds input/output and returns processed lengths in converters. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L63373)

  Using htmlElemDesc rather than name here, to emphasise the fact that otherwise there's a lookup overhead

  **Call shape [`htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L63373):**

  ```lm2
  document\html\libxml2\htmlAttrAllowed(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [HTMLparser.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5457)

  Source: [HTMLparser.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-380) · [LMX adapter: document.lm2:63360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63360) · [HTMLparser.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-384) · [LMX adapter: document.lm2:63360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d290060082c8b3e9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L63616)

  The HTML DTD allows a tag to implicitly close other tags. The list is kept in htmlStartClose array. This function checks if the element or one of it's children would autoclose the given tag.

  **Result:** 1 if autoclose, 0 otherwise

  **Call shape [`htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L63616):**

  ```lm2
  document\html\libxml2\htmlAutoCloseTag(input_doc input_name input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [HTMLparser.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1438)

  Source: [HTMLparser.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1424) · [HTMLparser.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-126) · [LMX adapter: document.lm2:63604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f853e8ad985646c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L63355)

  **Call shape [`htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L63355):**

  ```lm2
  document\html\libxml2\htmlElementAllowedHere(input_arg1 input_arg2)
  ```

  **C implementation:** [HTMLparser.c:5430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5430)

  Source: [HTMLparser.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-386) · [LMX adapter: document.lm2:63346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63346) · [HTMLparser.c:5430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f28a22cf311da822).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63898)

  **Call shape [`htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63898):**

  ```lm2
  document\html\libxml2\htmlElementStatusHere(input_arg1 input_arg2)
  ```

  **C implementation:** [HTMLparser.c:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5443)

  Source: [HTMLparser.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-388) · [LMX adapter: document.lm2:63890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63890) · [HTMLparser.c:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b25acf0a3821f4ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L63568)

  Take a block of UTF-8 chars in and try to convert it to an ASCII plus HTML entities block of chars out.

  **Result:** 0 if success, -2 if the transcoding fails, or -1 otherwise
  The value of `inlen` after return is the number of octets consumed
  as the return value is positive, else unpredictable.
  The value of `outlen` after return is the number of octets consumed.

  **Call shape [`htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L63568):**

  ```lm2
  document\html\libxml2\htmlEncodeEntities(input_out input_outlen input_in input_inlen input_quoteChar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Only supports HTML 4.

  </details>

  **C implementation:** [HTMLparser.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2053)

  Source: [HTMLparser.c:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2036) · [HTMLparser.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-181) · [LMX adapter: document.lm2:63551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63551)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c524fcd50efe970).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63948)

  Lookup the given entity in EntitiesTable

  **Result:** the associated htmlEntityDesc if found, NULL otherwise.

  **Call shape [`htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63948):**

  ```lm2
  document\html\libxml2\htmlEntityLookup(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Only supports HTML 4.

  TODO: the linear scan is really ugly, an hash table is really needed.

  </details>

  **C implementation:** [HTMLparser.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1894)

  Source: [HTMLparser.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1883) · [HTMLparser.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-115) · [LMX adapter: document.lm2:63941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16d58fa24bc5d4dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L64031)

  Lookup the given entity in EntitiesTable

  **Result:** the associated htmlEntityDesc if found, NULL otherwise.

  **Call shape [`htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L64031):**

  ```lm2
  document\html\libxml2\htmlEntityValueLookup(input_value)
  ```

  <a id="worked-capi_2e79d9d41fda12bb"></a>
  **LMX example · `htmlEntityValueLookup`**

  Save the address returned by `htmlEntityValueLookup` and check it before accessing the data.

  ```lm2
  @document\html\libxml2\XML_DEPRECATED_const_htmlEntityDesc: address := document\html\libxml2\htmlEntityValueLookup(givenValue)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Only supports HTML 4.

  TODO: the linear scan is really ugly, an hash table is really needed.

  </details>

  **C implementation:** [HTMLparser.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1925)

  Source: [HTMLparser.c:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1914) · [HTMLparser.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-118) · [LMX adapter: document.lm2:64024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64024)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e79d9d41fda12bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L63159)

  Set and return the previous value for handling HTML omitted tags.

  **Result:** the last value for 0 for no handling, 1 for auto insertion.

  **Call shape [`htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L63159):**

  ```lm2
  document\html\libxml2\htmlHandleOmittedElem(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use HTML_PARSE_NOIMPLIED

  </details>

  **C implementation:** [HTMLparser.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5415)

  Source: [HTMLparser.c:5405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5405) · [HTMLparser.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-190) · [LMX adapter: document.lm2:63152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4468d0dba82a2fb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63875)

  There is only few public functions.

  **Call shape [`htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63875):**

  ```lm2
  document\html\libxml2\htmlInitAutoClose()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This is a no-op.

  </details>

  **C implementation:** [HTMLparser.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1245)

  Source: [HTMLparser.c:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1241) · [HTMLparser.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-104) · [LMX adapter: document.lm2:63864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63864)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_051ff4681a148e3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L63663)

  The HTML DTD allows a tag to implicitly close other tags. The list is kept in htmlStartClose array. This function checks if a tag is autoclosed by one of it's child

  **Result:** 1 if autoclosed, 0 otherwise

  **Call shape [`htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L63663):**

  ```lm2
  document\html\libxml2\htmlIsAutoClosed(input_doc input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [HTMLparser.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1464)

  Source: [HTMLparser.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1452) · [HTMLparser.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-122) · [LMX adapter: document.lm2:63653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63653)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db9c43b7f028951b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63937)

  Check if an attribute is of content type Script

  **Result:** 1 is the attribute is a script 0 otherwise

  **Call shape [`htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63937):**

  ```lm2
  document\html\libxml2\htmlIsScriptAttribute(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Only supports HTML 4.

  </details>

  **C implementation:** [HTMLparser.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1568)

  Source: [HTMLparser.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1559) · [HTMLparser.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-187) · [LMX adapter: document.lm2:63923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63923)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0b2f5e39c4f7b3b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L63676)

  **Call shape [`htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L63676):**

  ```lm2
  document\html\libxml2\htmlNodeStatus(input_arg1 input_arg2)
  ```

  **C implementation:** [HTMLparser.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5472)

  Source: [HTMLparser.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-390) · [LMX adapter: document.lm2:63668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63668) · [HTMLparser.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5eb083bf48cb1e56).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63970)

  **Call shape [`htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63970):**

  ```lm2
  document\html\libxml2\htmlParseCharRef(input_ctxt)
  ```

  **C implementation:** [HTMLparser.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-3414)

  Source: [HTMLparser.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-135) · [LMX adapter: document.lm2:63964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63964)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb45d178916ffdae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L63490)

  **Call shape [`htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L63490):**

  ```lm2
  document\html\libxml2\htmlParseEntityRef(input_ctxt input_str)
  ```

  **C implementation:** [HTMLparser.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2858)

  Source: [HTMLparser.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-131) · [LMX adapter: document.lm2:63482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63482)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1b998525c62ee99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63959)

  Lookup the HTML tag in the ElementTable

  **Result:** the related htmlElemDesc or NULL if not found.

  **Call shape [`htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63959):**

  ```lm2
  document\html\libxml2\htmlTagLookup(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Only supports HTML 4.

  </details>

  **C implementation:** [HTMLparser.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1265)

  Source: [HTMLparser.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1256) · [HTMLparser.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-112) · [LMX adapter: document.lm2:63952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34f49b53634b8f84).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L63546)

  Take a block of UTF-8 chars in and try to convert it to an ASCII plus HTML entities block of chars out.

  **Result:** 0 if success, -2 if the transcoding fails, or -1 otherwise
  The value of `inlen` after return is the number of octets consumed
  as the return value is positive, else unpredictable.
  The value of `outlen` after return is the number of octets consumed.

  **Call shape [`htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L63546):**

  ```lm2
  document\html\libxml2\htmlUTF8ToHtml(input_out input_outlen input_in input_inlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [HTMLparser.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1952)

  Source: [HTMLparser.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1936) · [HTMLparser.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLparser.h&lang=en#line-175) · [LMX adapter: document.lm2:63531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63531)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c11e7de2ea85a2a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-serialization"></a>
## HTML output

Serialization writes a document or node to memory, a file or an output stream. Formatting and encoding are selected separately from tree content.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Serialization destination: a file, stream or returned buffer/length. Encoding/format/options controls representation; depth sets the node’s initial output level. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63706)

  **Call shape [`htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63706):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpFormatOutput(input_buf input_cur input_encoding input_format)
  ```

  **C implementation:** [HTMLtree.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1159)

  Source: [HTMLtree.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-104) · [LMX adapter: document.lm2:63695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63695)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c731cf166741cf73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63690)

  **Call shape [`htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63690):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpOutput(input_buf input_cur input_encoding)
  ```

  **C implementation:** [HTMLtree.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1175)

  Source: [HTMLtree.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-100) · [LMX adapter: document.lm2:63681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63681)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efccc1b94bd67996).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L63308)

  Serialize an HTML document to an open `FILE`.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L63308):**

  ```lm2
  document\html\libxml2\htmlDocDump(input_f input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the encoding of the document. If the document has no
  encoding, ASCII with HTML 4.0 named character entities will
  be used. This is inefficient compared to UTF-8 and might be
  changed in a future version.

  Enables "formatting" unconditionally which is typically
  undesired.

  Use of this function is DISCOURAGED in favor of
  #htmlNodeDumpFileFormat.

  </details>

  **C implementation:** [HTMLtree.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1205)

  Source: [HTMLtree.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1186) · [HTMLtree.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-75) · [LMX adapter: document.lm2:63299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63299)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3a5bf4c89e476eb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L63631)

  Same as #htmlDocDumpMemoryFormat with `format` set to 1 which is typically undesired. Also see the warnings there. Use of this function is DISCOURAGED in favor of #htmlDocContentDumpFormatOutput.

  **Call shape [`htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L63631):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemory(input_cur input_mem input_size)
  ```

  **C implementation:** [HTMLtree.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-651)

  Source: [HTMLtree.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-640) · [HTMLtree.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-50) · [LMX adapter: document.lm2:63621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63621)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_32961f78c865db65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L63648)

  Serialize an HTML node to a memory, also returning the size of the result. It's up to the caller to free the memory.

  **Call shape [`htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L63648):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemoryFormat(input_cur input_mem input_size input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the encoding of the document. If the document has no
  encoding, ASCII with HTML 4.0 named character entities will
  be used. This is inefficient compared to UTF-8 and might be
  changed in a future version.

  </details>

  **C implementation:** [HTMLtree.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-602)

  Source: [HTMLtree.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-587) · [HTMLtree.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-54) · [LMX adapter: document.lm2:63636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63636)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12cfd49e6d4a9b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L63584)

  Serialize an HTML node to an xmlBuffer. Always uses UTF-8.

  **Result:** the number of bytes written or -1 in case of error

  **Call shape [`htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L63584):**

  ```lm2
  document\html\libxml2\htmlNodeDump(input_buf input_doc input_cur)
  ```

  **C implementation:** [HTMLtree.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-511)

  Source: [HTMLtree.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-502) · [HTMLtree.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-71) · [LMX adapter: document.lm2:63573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63573)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af4115cfda5bbee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L63323)

  Same as #htmlNodeDumpFileFormat with `format` set to 1 which is typically undesired. Use of this function is DISCOURAGED in favor of #htmlNodeDumpFileFormat.

  **Call shape [`htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L63323):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFile(input_out input_doc input_cur)
  ```

  **C implementation:** [HTMLtree.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-583)

  Source: [HTMLtree.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-573) · [HTMLtree.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-78) · [LMX adapter: document.lm2:63313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63313)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_14ee6c5bfc4105f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63341)

  **Call shape [`htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63341):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFileFormat(input_out input_doc input_cur input_encoding input_format)
  ```

  **C implementation:** [HTMLtree.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-548)

  Source: [HTMLtree.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-82) · [LMX adapter: document.lm2:63328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63328)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3d54f6a39afe1df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63740)

  **Call shape [`htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63740):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFormatOutput(input_buf input_doc input_cur input_encoding input_format)
  ```

  **C implementation:** [HTMLtree.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1128)

  Source: [HTMLtree.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-94) · [LMX adapter: document.lm2:63727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63727)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bca5c497b46a5686).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63722)

  **Call shape [`htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63722):**

  ```lm2
  document\html\libxml2\htmlNodeDumpOutput(input_buf input_doc input_cur input_encoding)
  ```

  **C implementation:** [HTMLtree.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1145)

  Source: [HTMLtree.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-89) · [LMX adapter: document.lm2:63711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63711)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8b4eb78c9f6bff90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L63243)

  Serialize an HTML document to a file.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L63243):**

  ```lm2
  document\html\libxml2\htmlSaveFile(input_filename input_cur)
  ```

  <a id="worked-capi_ed6778065df8e8b0"></a>
  **LMX example · `htmlSaveFile`**

  Compare the result of `htmlSaveFile` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\html\libxml2\htmlSaveFile(filename cur)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Same as #htmlSaveFileFormat with `encoding` set to NULL and
  `format` set to 1 which is typically undesired.

  Use of this function is DISCOURAGED in favor of
  #htmlSaveFileFormat.

  </details>

  **C implementation:** [HTMLtree.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1243)

  Source: [HTMLtree.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1229) · [HTMLtree.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-59) · [LMX adapter: document.lm2:63234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed6778065df8e8b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L63259)

  Serialize an HTML document to a file.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L63259):**

  ```lm2
  document\html\libxml2\htmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Same as #htmlSaveFileFormat with `format` set to 1 which is
  typically undesired. Also see the warnings there. Use of this
  function is DISCOURAGED in favor of #htmlSaveFileFormat.

  </details>

  **C implementation:** [HTMLtree.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1308)

  Source: [HTMLtree.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1295) · [HTMLtree.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-62) · [LMX adapter: document.lm2:63248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d0119b3a4c861ae0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63277)

  Serialize an HTML document to a file using a given encoding.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L63277):**

  ```lm2
  document\html\libxml2\htmlSaveFileFormat(input_filename input_cur input_encoding input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `filename` is `"-"`, stdout is used. This is potentially
  insecure and might be changed in a future version.

  If encoding is NULL, ASCII with HTML 4.0 named character entities
  will be used. This is inefficient compared to UTF-8 and might be
  changed in a future version.

  Sets or updates meta tags containing the character encoding.

  </details>

  **C implementation:** [HTMLtree.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1266)

  Source: [HTMLtree.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1247) · [HTMLtree.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-66) · [LMX adapter: document.lm2:63264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63264)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59a27fc74244c192).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-tree"></a>
## Tree, elements and properties

A document holds HTML structure and encoding information. Helpers identify tag and attribute properties; error facilities report parsing outcomes.

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Document/DTD identifiers, encoding and an HTML error code for diagnostic text. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63869)

  **Call shape [`htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63869):**

  ```lm2
  document\html\libxml2\htmlDefaultSAXHandlerInit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is a no-op. Call #xmlInitParser to
  initialize the library.

  </details>

  **C implementation:** [SAX2.c:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2838)

  Source: [SAX2.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2833) · [SAX2.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-165) · [LMX adapter: document.lm2:63864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63864)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3037e19b85c044a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L64019)

  Look up and encoding declaration in the meta tags.

  **Result:** the encoding ot NULL if not found.

  **Call shape [`htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L64019):**

  ```lm2
  document\html\libxml2\htmlGetMetaEncoding(input_doc)
  ```

  <a id="worked-capi_988e44ca2edb0836"></a>
  **LMX example · `htmlGetMetaEncoding`**

  Save the address returned by `htmlGetMetaEncoding` and check it before accessing the data.

  ```lm2
  const: @document\html\libxml2\xmlChar: address := document\html\libxml2\htmlGetMetaEncoding(doc)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The returned string points into attribute content and can contain
  trailing garbage. It should be copied before modifying or freeing
  nodes.

  </details>

  **C implementation:** [HTMLtree.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-264)

  Source: [HTMLtree.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-253) · [HTMLtree.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-44) · [LMX adapter: document.lm2:64012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64012)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_988e44ca2edb0836).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63930)

  Determine if a given attribute is a boolean attribute. This doesn't handle HTML5.

  **Result:** false if the attribute is not boolean, true otherwise.

  **Call shape [`htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63930):**

  ```lm2
  document\html\libxml2\htmlIsBooleanAttr(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [HTMLtree.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-361)

  Source: [HTMLtree.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-351) · [HTMLtree.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-113) · [LMX adapter: document.lm2:63923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63923)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_30d6fec7ef74dd90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63911)

  Creates a new HTML document

  **Result:** a new document

  **Call shape [`htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63911):**

  ```lm2
  document\html\libxml2\htmlNewDoc(input_URI input_ExternalID)
  ```

  **C implementation:** [HTMLparser.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2279)

  Source: [HTMLparser.c:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2271) · [HTMLtree.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-35) · [LMX adapter: document.lm2:63903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63903)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae9c41d03439067e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63919)

  Creates a new HTML document without a DTD node if `URI` and `publicId` are NULL

  **Result:** a new document, do not initialize the DTD if not provided

  **Call shape [`htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63919):**

  ```lm2
  document\html\libxml2\htmlNewDocNoDtD(input_URI input_ExternalID)
  ```

  **C implementation:** [HTMLparser.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2229)

  Source: [HTMLparser.c:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2220) · [HTMLtree.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-41) · [LMX adapter: document.lm2:63903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63903)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_768c5290e505c981).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63599)

  Creates or updates a meta tag with an encoding declaration.

  **Result:** 0 in case of success, 1 if no head element was found or
  arguments are invalid and -1 if memory allocation failed.

  **Call shape [`htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63599):**

  ```lm2
  document\html\libxml2\htmlSetMetaEncoding(input_doc input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: This will not change the document content encoding.

  </details>

  **C implementation:** [HTMLtree.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-299)

  Source: [HTMLtree.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-288) · [HTMLtree.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FHTMLtree.h&lang=en#line-46) · [LMX adapter: document.lm2:63589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63589)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1889663e66243c7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62871)

  Convert a hubbub error value to a string

  **Result:** Pointer to string representation of error, or NULL if unknown.

  **Call shape [`hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62871):**

  ```lm2
  document\html\libhubbub\hubbub_error_to_string(input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert a hubbub error code to a string

  </details>

  **C implementation:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

  Source: [errors.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=en#line-12) · [errors.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=en#line-34) · [LMX adapter: document.lm2:62864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62864)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_17cca74c4d6d4e21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: errors.h:35 (libhubbub: hubbub_error_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=en#line-35) · [LMX adapter: document.lm2:62864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-62864)

[All operator groups](../operators.en.md)
