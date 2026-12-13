# XML parsing and SAX

XML parsing and SAX — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107023) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107358) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-parsing"></a>
## XML parsing and SAX

Parse XML from a file, memory or a stream. A context retains parse state; push parsing accepts chunks, SAX reports events, and tree parsing returns a document.

### Creating and configuring parsers

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\xml\xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L107201)

  Convert parsed tree in EBCDIC

  **Result:** Any errors found during conversion.

  **Call shape [`apr_xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L107201):**

  ```lm2
  document\xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
  ```

  **C implementation:** [apr_xml.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-1067)

  Source: [apr_xml.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-342) · [LMX adapter: document.lm2:107190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107190) · [apr_xml.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-349) · [LMX adapter: document.lm2:107190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107190)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b6e55c2f95b75803).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L107331)

  Create an XML parser

  **Result:** The new parser.

  **Call shape [`apr_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L107331):**

  ```lm2
  document\xml\apr_util\xml_parser_create(input_pool)
  ```

  **C implementation:** [apr_xml.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-403)

  Source: [apr_xml.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-210) · [LMX adapter: document.lm2:107324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107324) · [apr_xml.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-215) · [LMX adapter: document.lm2:107324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3692513054f2805c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L107319)

  Terminate the parsing and return the result Use apr_xml_parser_geterror() to get more error information.

  **Result:** Any errors found during the final stage of parsing.

  **Call shape [`apr_xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L107319):**

  ```lm2
  document\xml\apr_util\xml_parser_done(input_parser input_pdoc)
  ```

  **C implementation:** [apr_xml.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-471)

  Source: [apr_xml.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-246) · [LMX adapter: document.lm2:107309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107309) · [apr_xml.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-254) · [LMX adapter: document.lm2:107309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3281e187ff1818ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L107288)

  Feed input into the parser Use apr_xml_parser_geterror() to get more error information.

  **Result:** Any errors found during parsing.

  **Call shape [`apr_xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L107288):**

  ```lm2
  document\xml\apr_util\xml_parser_feed(input_parser input_data input_len)
  ```

  **C implementation:** [apr_xml.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-464)

  Source: [apr_xml.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-234) · [LMX adapter: document.lm2:107277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107277) · [apr_xml.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-242) · [LMX adapter: document.lm2:107277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_df4075d3db8503a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L107304)

  Fetch additional error information from the parser.

  **Result:** The error buffer

  **Call shape [`apr_xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L107304):**

  ```lm2
  document\xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
  ```

  **C implementation:** [apr_xml.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-487)

  Source: [apr_xml.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-257) · [LMX adapter: document.lm2:107293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107293) · [apr_xml.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-264) · [LMX adapter: document.lm2:107293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107293)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d2bcfb720127f5a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L120741)

  Create a buffered parser input for progressive parsing.

  **Result:** the new parser input or NULL

  **Call shape [`xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L120741):**

  ```lm2
  document\xml\libxml2\xmlAllocParserInputBuffer(input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlNewInputFrom*.

  The encoding argument is deprecated and should be set to
  XML_CHAR_ENCODING_NONE. The encoding can be changed with
  #xmlSwitchEncoding or #xmlSwitchEncodingName later on.

  </details>

  **C implementation:** [xmlIO.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1324)

  Source: [xmlIO.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1311) · [xmlIO.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-198) · [LMX adapter: document.lm2:120734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120734)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f74831ceff5d13b9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119003)

  Same as #xmlCtxtReset

  **Call shape [`xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119003):**

  ```lm2
  document\xml\libxml2\xmlClearParserCtxt(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlCtxtReset

  </details>

  **C implementation:** [parserInternals.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3499)

  Source: [parserInternals.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3491) · [parser.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1601) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5fd554e0ee4b5d25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117510)

  Creates a parser context for an XML in-memory document.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117510):**

  ```lm2
  document\xml\libxml2\xmlCreateDocParserCtxt(input_cur)
  ```

  **C implementation:** [parser.c:12934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12934)

  Source: [parser.c:12927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12927) · [parser.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1612) · [LMX adapter: document.lm2:117503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f500708203c9a31f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108015)

  Parser context.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108015):**

  ```lm2
  document\xml\libxml2\xmlCreateFileParserCtxt(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a parser context for a file content.
  Automatic support for ZLIB/Compress compressed document is provided
  by default if found at compile-time.

  deprecated: Use #xmlNewParserCtxt and #xmlCtxtReadFile.

  </details>

  **C implementation:** [parser.c:12498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12498)

  Source: [parser.c:12487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12487) · [parserInternals.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-261) · [LMX adapter: document.lm2:108008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108008)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5717018a264b2a07).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114834)

  Special I/O mode.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114834):**

  ```lm2
  document\xml\libxml2\xmlCreateIOParserCtxt(input_sax input_user_data input_ioread input_ioclose input_ioctx input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a parser context for using the XML parser with an existing
  I/O stream

  </details>

  **C implementation:** [parser.c:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11461)

  Source: [parser.c:11448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11448) · [parser.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1631) · [LMX adapter: document.lm2:114817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114817)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d4c7b864966de0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108520)

  Create a parser context for an XML in-memory document. The input buffer must not contain a terminating null byte.

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108520):**

  ```lm2
  document\xml\libxml2\xmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  **C implementation:** [parser.c:12737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12737)

  Source: [parser.c:12728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12728) · [parserInternals.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-270) · [LMX adapter: document.lm2:108510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_18acc4dbce286e2c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114812)

  Interfaces for the Push mode.

  **Result:** the new parser context or NULL if a memory allocation
  failed.

  **Call shape [`xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L114812):**

  ```lm2
  document\xml\libxml2\xmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a parser context for using the XML parser in push mode.
  See #xmlParseChunk.

  Passing an initial chunk is useless and deprecated.

  The push parser doesn't support recovery mode or the
  XML_PARSE_NOBLANKS option.

  `filename` is used as base URI to fetch external entities and for
  error reports.

  </details>

  **C implementation:** [parser.c:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11395)

  Source: [parser.c:11373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11373) · [parser.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1615) · [LMX adapter: document.lm2:114797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114797)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f7ab8f62b26e00b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108558)

  Create a parser context for a file or URL content. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time and for file accesses

  **Result:** the new parser context or NULL

  **Call shape [`xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L108558):**

  ```lm2
  document\xml\libxml2\xmlCreateURLParserCtxt(input_filename input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlNewParserCtxt and #xmlCtxtReadFile.

  </details>

  **C implementation:** [parser.c:12462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12462)

  Source: [parser.c:12450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12450) · [parserInternals.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-267) · [LMX adapter: document.lm2:108548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e910b7cc7d4b750d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L119400)

  Handle an out-of-memory error.

  **Call shape [`xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L119400):**

  ```lm2
  document\xml\libxml2\xmlCtxtErrMemory(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [parserInternals.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-178)

  Source: [parserInternals.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-171) · [parserInternals.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-278) · [LMX adapter: document.lm2:119395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_613c6a6a63da9c12).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L119331)

  **Result:** the dictionary.

  **Call shape [`xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L119331):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDict(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3137)

  Source: [parserInternals.c:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3130) · [parser.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1917) · [LMX adapter: document.lm2:119325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119325)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a50758b8e0351774).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L113989)

  Return data from the doctype declaration.

  **Result:** 0 on success, -1 if argument is invalid

  **Call shape [`xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L113989):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDocTypeDecl(input_ctxt input_name input_systemId input_publicId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should only be used by SAX callbacks.

  since: 2.15.0

  </details>

  **C implementation:** [parserInternals.c:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3361)

  Source: [parserInternals.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3347) · [parser.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1951) · [LMX adapter: document.lm2:113978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fefb846e6ac5eb68).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L119342)

  **Result:** the parsed document or NULL if a fatal error occurred when
  parsing. The document must be freed by the caller. Resets the
  context's document to NULL.

  **Call shape [`xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L119342):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDocument(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3209)

  Source: [parserInternals.c:3200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3200) · [parser.h:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1927) · [LMX adapter: document.lm2:119335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119335)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_849f32c875a09f7d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L113735)

  Return input position.

  **Result:** 0 on success, -1 if arguments are invalid

  **Call shape [`xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L113735):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetInputPosition(input_ctxt input_inputIndex input_filname input_line input_col input_bytePos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should only be used by error handlers or SAX callbacks.

  Because of entities, there can be multiple inputs. Non-negative
  values of `inputIndex` (0, 1, 2, ...)  select inputs starting
  from the outermost input. Negative values (-1, -2, ...) select
  inputs starting from the innermost input.

  The byte position is counted in possibly decoded UTF-8 bytes,
  so it won't match the position in the raw input data.

  since: 2.15.0

  </details>

  **C implementation:** [parserInternals.c:3402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3402)

  Source: [parserInternals.c:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3378) · [parser.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1956) · [LMX adapter: document.lm2:113719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113719)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d685ed4337277c6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L113754)

  Return window into input data.

  **Result:** 0 on success, -1 if arguments are invalid

  **Call shape [`xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L113754):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetInputWindow(input_ctxt input_inputIndex input_startOut input_sizeInOut input_offsetOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should only be used by error handlers or SAX callbacks.
  The returned pointer is only valid until the callback returns.

  Because of entities, there can be multiple inputs. Non-negative
  values of `inputIndex` (0, 1, 2, ...)  select inputs starting
  from the outermost input. Negative values (-1, -2, ...) select
  inputs starting from the innermost input.

  since: 2.15.0

  </details>

  **C implementation:** [parserInternals.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3461)

  Source: [parserInternals.c:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3438) · [parser.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1963) · [LMX adapter: document.lm2:113740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113740)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ee50c18225d53ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117293)

  Get the last error raised.

  **Result:** NULL if no error occurred or a pointer to the error

  **Call shape [`xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117293):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetLastError(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the XML parser typically doesn't stop after
  encountering an error and will often report multiple errors.
  Most of the time, the last error isn't useful. Future
  versions might return the first parser error instead.

  </details>

  **C implementation:** [parserInternals.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-141)

  Source: [parserInternals.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-129) · [xmlerror.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1053) · [LMX adapter: document.lm2:117286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08f3d75c26c62daf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L119353)

  Return the current node being parsed.

  **Result:** the current node.

  **Call shape [`xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L119353):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetNode(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is only useful if the default SAX callbacks which build
  a document tree are intercepted. This mode of operation is
  fragile and discouraged.

  Returns the current element node, or the document node if no
  element was parsed yet.

  since: 2.15.0

  </details>

  **C implementation:** [parserInternals.c:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3338)

  Source: [parserInternals.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3322) · [parser.h:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1949) · [LMX adapter: document.lm2:119346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119346)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2da1c0dc9e8f2a55).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L119128)

  Get the current options of the parser context.

  **Result:** the current options set in the parser context, or -1 if ctxt is NULL.

  **Call shape [`xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L119128):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetOptions(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parser.c:13271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13271)

  Source: [parser.c:13262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13262) · [parser.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1899) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb6926f8f8195823).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L119184)

  **Result:** the private application data.

  **Call shape [`xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L119184):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetPrivate(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3077)

  Source: [parserInternals.c:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3070) · [parser.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1907) · [LMX adapter: document.lm2:119172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2ab977c8c52a6600).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L119381)

  **Result:** the SAX handler struct. This is not a copy and must not
  be freed. Handlers can be updated.

  **Call shape [`xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L119381):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetSaxHandler(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3173)

  Source: [parserInternals.c:3165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3165) · [parser.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1922) · [LMX adapter: document.lm2:119375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119375)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d47272a6d8696ef9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L119134)

  **Result:** the value from the standalone document declaration.

  **Call shape [`xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L119134):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetStandalone(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parser.c:10356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10356)

  Source: [parser.c:10349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10349) · [parser.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1943) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c376118e016a0b58).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L119437)

  Get well-formedness and validation status after parsing. Also reports catastrophic errors which are not related to parsing like out-of-memory, I/O or other errors.

  **Result:** a bitmask of XML_STATUS_* flags ORed together.

  **Call shape [`xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L119437):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetStatus(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-449)

  Source: [parserInternals.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-438) · [parser.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1945) · [LMX adapter: document.lm2:119429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c580973a04794514).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L119191)

  Return user data.

  **Result:** the user data.

  **Call shape [`xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L119191):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetUserData(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return user data of a custom SAX parser or the parser context
  itself if unset.

  since: 2.15.0

  </details>

  **C implementation:** [parserInternals.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3315)

  Source: [parserInternals.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3303) · [parser.h:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1947) · [LMX adapter: document.lm2:119172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bfbb3bc77b52ed2b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L119321)

  **Result:** the version from the XML declaration.

  **Call shape [`xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L119321):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetVersion(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parser.c:10342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10342)

  Source: [parser.c:10335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10335) · [parser.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1939) · [LMX adapter: document.lm2:119309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119309)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52e247a5ea71ae38).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L119140)

  **Result:** 1 if this is a HTML parser context, 0 otherwise.

  **Call shape [`xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L119140):**

  ```lm2
  document\xml\libxml2\xmlCtxtIsHtml(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3237)

  Source: [parserInternals.c:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3230) · [parser.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1929) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c934f4a13dcf4d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L119147)

  Check whether a DTD subset is being parsed.

  **Result:** the subset status

  **Call shape [`xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L119147):**

  ```lm2
  document\xml\libxml2\xmlCtxtIsInSubset(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should only be used by SAX callbacks.

  Return values are

  - 0: not in DTD
  - 1: in internal DTD subset
  - 2: in external DTD subset

  since: 2.15.0

  </details>

  **C implementation:** [parserInternals.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3280)

  Source: [parserInternals.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3263) · [parser.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1933) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3b448f701754bb5d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L119154)

  Check whether the parser is stopped.

  **Result:** 1 if the parser is stopped, 0 otherwise.

  **Call shape [`xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L119154):**

  ```lm2
  document\xml\libxml2\xmlCtxtIsStopped(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parser is stopped on fatal (non-wellformedness) errors or
  on user request with #xmlStopParser.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3256)

  Source: [parserInternals.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3244) · [parser.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1931) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5a4af22306ed91c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L114272)

  Parse a well-balanced chunk of XML matching the 'content' production.

  **Result:** a node list or NULL in case of error.

  **Call shape [`xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L114272):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseContent(input_ctxt input_input input_node input_hasTextDecl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Namespaces in scope of `node` and entities of `node`'s document are
  recognized. When validating, the DTD of `node`'s document is used.

  Always consumes `input` even in error case.

  since: 2.14.0

  </details>

  **C implementation:** [parser.c:12043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12043)

  Source: [parser.c:12026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12026) · [parser.h:2014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2014) · [LMX adapter: document.lm2:114259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_53d5997329a80b54).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L114192)

  Parse an XML document and return the resulting document tree. Takes ownership of the input object.

  **Result:** the resulting document tree or NULL

  **Call shape [`xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L114192):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDocument(input_ctxt input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [parser.c:13363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13363)

  Source: [parser.c:13352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13352) · [parser.h:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2011) · [LMX adapter: document.lm2:114183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d221095454d3ac0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L119364)

  Pops the top parser input from the input stack

  **Result:** the input just removed

  **Call shape [`xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L119364):**

  ```lm2
  document\xml\libxml2\xmlCtxtPopInput(input_ctxt)
  ```

  **C implementation:** [parser.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-1996)

  Source: [parser.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-1989) · [parserInternals.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-308) · [LMX adapter: document.lm2:119357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119357)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0cfcf022a81ed8e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L114179)

  Pushes a new parser input on top of the input stack

  **Result:** -1 in case of error, the index in the stack otherwise

  **Call shape [`xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L114179):**

  ```lm2
  document\xml\libxml2\xmlCtxtPushInput(input_ctxt input_input)
  ```

  **C implementation:** [parser.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-1928)

  Source: [parser.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-1920) · [parserInternals.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-305) · [LMX adapter: document.lm2:114170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1723f9dc7448adf7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L113826)

  Parse an XML in-memory document and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L113826):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `URL` is used as base to resolve external entities and for error
  reporting.

  </details>

  **C implementation:** [parser.c:13602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13602)

  Source: [parser.c:13588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13588) · [parser.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2019) · [LMX adapter: document.lm2:113812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113812)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2ebaad8662ce443c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L113714)

  Parse an XML document from a file descriptor and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L113714):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE that the file descriptor will not be closed when the
  context is freed or reset.

  `URL` is used as base to resolve external entities and for error
  reporting.

  </details>

  **C implementation:** [parser.c:13702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13702)

  Source: [parser.c:13685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13685) · [parser.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2037) · [LMX adapter: document.lm2:113700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_478082334d440701).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L113569)

  Parse an XML file from the filesystem or a global, user-defined resource loader.

  **Result:** the resulting document tree

  **Call shape [`xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L113569):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  **C implementation:** [parser.c:13632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13632)

  Source: [parser.c:13621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13621) · [parser.h:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2025) · [LMX adapter: document.lm2:113557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113557)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_49cbd5f98bbe2dfc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L114350)

  Parse an XML document from I/O functions and source and build a tree. This reuses the existing `ctxt` parser context

  **Result:** the resulting document tree

  **Call shape [`xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L114350):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `URL` is used as base to resolve external entities and for error
  reporting.

  </details>

  **C implementation:** [parser.c:13737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13737)

  Source: [parser.c:13720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13720) · [parser.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2043) · [LMX adapter: document.lm2:114331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114331)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7464a7b7edbdd858).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L113609)

  Parse an XML in-memory document and build a tree. The input buffer must not contain a terminating null byte.

  **Result:** the resulting document tree

  **Call shape [`xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L113609):**

  ```lm2
  document\xml\libxml2\xmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `URL` is used as base to resolve external entities and for error
  reporting.

  </details>

  **C implementation:** [parser.c:13666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13666)

  Source: [parser.c:13650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13650) · [parser.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2030) · [LMX adapter: document.lm2:113593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c7aab4296c07f3be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L119406)

  Reset a parser context

  **Call shape [`xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L119406):**

  ```lm2
  document\xml\libxml2\xmlCtxtReset(input_ctxt)
  ```

  **C implementation:** [parser.c:13035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13035)

  Source: [parser.c:13029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13029) · [parser.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1891) · [LMX adapter: document.lm2:119395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06c7e440dd579d4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117302)

  Reset the last parser error to success. This does not change the well-formedness status.

  **Call shape [`xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117302):**

  ```lm2
  document\xml\libxml2\xmlCtxtResetLastError(input_ctx)
  ```

  **C implementation:** [parserInternals.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-159)

  Source: [parserInternals.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-152) · [xmlerror.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1055) · [LMX adapter: document.lm2:117297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54b21f5b25ebb2f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L113588)

  Reset a push parser context

  **Result:** 0 in case of success and 1 in case of error

  **Call shape [`xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L113588):**

  ```lm2
  document\xml\libxml2\xmlCtxtResetPush(input_ctxt input_chunk input_size input_filename input_encoding)
  ```

  **C implementation:** [parser.c:13142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13142)

  Source: [parser.c:13131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13131) · [parser.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1893) · [LMX adapter: document.lm2:113574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113574)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2d45873fb3b68933).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L114312)

  Installs a custom implementation to convert between character encodings.

  **Call shape [`xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L114312):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetCharEncConvImpl(input_ctxt input_impl input_vctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This bypasses legacy feature like global encoding handlers or
  encoding aliases.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1158)

  Source: [parserInternals.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1145) · [parser.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1977) · [LMX adapter: document.lm2:114303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114303)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_758a2cd4807d45e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L114094)

  Set the dictionary. This should only be done immediately after creating a parser context.

  **Call shape [`xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L114094):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetDict(input_ctxt input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3154)

  Source: [parserInternals.c:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3144) · [parser.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1919) · [LMX adapter: document.lm2:114087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bdbb1d41447154f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L114379)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Call shape [`xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L114379):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetErrorHandler(input_ctxt input_handler input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you only want to disable parser errors being printed to
  stderr, use xmlParserOption XML_PARSE_NOERROR.

  This is the recommended way to collect errors from the parser and
  takes precedence over all other error reporting mechanisms.
  These are (in order of precedence):

  - per-context structured handler (#xmlCtxtSetErrorHandler)
  - per-context structured "serror" SAX handler
  - global structured handler (#xmlSetStructuredErrorFunc)
  - per-context generic "error" and "warning" SAX handlers
  - global generic handler (#xmlSetGenericErrorFunc)
  - print to stderr

  since: 2.13.0

  </details>

  **C implementation:** [parserInternals.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-120)

  Source: [parserInternals.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-96) · [parser.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1969) · [LMX adapter: document.lm2:114369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114369)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d68fb219518e15ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L114298)

  To protect against exponential entity expansion ("billion laughs"), the size of serialized output is (roughly) limited to the input size multiplied by this factor. The default value is 5.

  **Call shape [`xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L114298):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetMaxAmplification(input_ctxt input_maxAmpl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When working with documents making heavy use of entity expansion, it can
  be necessary to increase the value. For security reasons, this should only
  be considered when processing trusted input.

  </details>

  **C implementation:** [parser.c:13343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13343)

  Source: [parser.c:13330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13330) · [parser.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1981) · [LMX adapter: document.lm2:114290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114290)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a75e4ad7a07c8844).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L113687)

  Applies the options to the parser context. Unset options are cleared.

  **Result:** 0 in case of success, the set of unknown or unimplemented options
  in case of error.

  **Call shape [`xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L113687):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  With older versions, you can use #xmlCtxtUseOptions.

  </details>

  **C implementation:** [parser.c:13252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13252)

  Source: [parser.c:13238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13238) · [parser.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1901) · [LMX adapter: document.lm2:113678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113678)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6be2e96d14fc783c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L113777)

  Set the private application data.

  **Call shape [`xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L113777):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetPrivate(input_ctxt input_priv)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3093)

  Source: [parserInternals.c:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3084) · [parser.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1909) · [LMX adapter: document.lm2:113770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_74d277b7a3ca2acd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L114364)

  Installs a custom callback to load documents, DTDs or external entities.

  **Call shape [`xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L114364):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetResourceLoader(input_ctxt input_loader input_vctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `vctxt` is NULL, the parser context will be passed.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2644)

  Source: [parserInternals.c:2632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2632) · [parser.h:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1973) · [LMX adapter: document.lm2:114355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114355)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_175fc8ff2c72e261).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L113959)

  Set the SAX handler struct to a copy of `sax`.

  **Result:** 0 on success or -1 if arguments are invalid or a memory
  allocation failed.

  **Call shape [`xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L113959):**

  ```lm2
  document\xml\libxml2\xmlCtxtSetSaxHandler(input_ctxt input_sax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3191)

  Source: [parserInternals.c:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3180) · [parser.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1924) · [LMX adapter: document.lm2:113950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113950)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_adde7f2dc3248436).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L113695)

  Applies the options to the parser context. The following options are never cleared and can only be enabled:

  **Result:** 0 in case of success, the set of unknown or unimplemented options
  in case of error.

  **Call shape [`xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L113695):**

  ```lm2
  document\xml\libxml2\xmlCtxtUseOptions(input_ctxt input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - XML_PARSE_NOERROR
  - XML_PARSE_NOWARNING
  - XML_PARSE_NONET
  - XML_PARSE_NSCLEAN
  - XML_PARSE_NOCDATA
  - XML_PARSE_COMPACT
  - XML_PARSE_OLD10
  - XML_PARSE_HUGE
  - XML_PARSE_OLDSAX
  - XML_PARSE_IGNORE_ENC
  - XML_PARSE_BIG_LINES

  deprecated: Use #xmlCtxtSetOptions.

  </details>

  **C implementation:** [parser.c:13303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13303)

  Source: [parser.c:13279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13279) · [parser.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1904) · [LMX adapter: document.lm2:113678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113678)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16f0e945c2a0db54).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119412)

  Free all the memory used by a parser context. However the parsed document in ctxt->myDoc is not freed.

  **Call shape [`xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119412):**

  ```lm2
  document\xml\libxml2\xmlFreeParserCtxt(input_ctxt)
  ```

  **C implementation:** [parserInternals.c:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2946)

  Source: [parserInternals.c:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2938) · [parser.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1603) · [LMX adapter: document.lm2:119395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5b0080da7067e19d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L119467)

  Free up the memory used by a buffered parser input

  **Call shape [`xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L119467):**

  ```lm2
  document\xml\libxml2\xmlFreeParserInputBuffer(input_in)
  ```

  **C implementation:** [xmlIO.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1411)

  Source: [xmlIO.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1405) · [xmlIO.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-235) · [LMX adapter: document.lm2:119462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d9f8f8272aa7b02e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L116843)

  **Call shape [`xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L116843):**

  ```lm2
  document\xml\libxml2\xmlInitGlobals()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Alias for #xmlInitParser.

  </details>

  **C implementation:** [globals.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-350)

  Source: [globals.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-347) · [parser.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1385) · [LMX adapter: document.lm2:116791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f43fea9cd3c6ae31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119484)

  Initialize (set to initial state) node info sequence

  **Call shape [`xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119484):**

  ```lm2
  document\xml\libxml2\xmlInitNodeInfoSeq(input_seq)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3539)

  Source: [parserInternals.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3531) · [parser.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1657) · [LMX adapter: document.lm2:119472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dd24c7a025727aa7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L117081)

  Init/Cleanup

  **Call shape [`xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L117081):**

  ```lm2
  document\xml\libxml2\xmlInitParser()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialization function for the XML parser.

  For older versions, it's recommended to call this function once
  from the main thread before using the library in multithreaded
  programs.

  Since 2.14.0, there's no distinction between threads. It should
  be unnecessary to call this function.

  </details>

  **C implementation:** [threads.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-404)

  Source: [threads.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-393) · [parser.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1376) · [LMX adapter: document.lm2:117052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3beece5f01d404ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119161)

  Initialize a parser context

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L119161):**

  ```lm2
  document\xml\libxml2\xmlInitParserCtxt(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function which will be made private in a future
  version.

  </details>

  **C implementation:** [parserInternals.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2933)

  Source: [parserInternals.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2922) · [parser.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1598) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c17c453176d76ac7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L116849)

  Library wide APIs.

  **Call shape [`xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L116849):**

  ```lm2
  document\xml\libxml2\xmlInitThreads()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Alias for #xmlInitParser.

  </details>

  **C implementation:** [threads.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-313)

  Source: [threads.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-309) · [threads.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-52) · [LMX adapter: document.lm2:116791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_23330fa059ce8c0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117018)

  Parser contexts handling.

  **Result:** the xmlParserCtxt or NULL

  **Call shape [`xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L117018):**

  ```lm2
  document\xml\libxml2\xmlNewParserCtxt()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocate and initialize a new parser context.

  </details>

  **C implementation:** [parserInternals.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3032)

  Source: [parserInternals.c:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3025) · [parser.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1589) · [LMX adapter: document.lm2:117011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117011)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed3204719edbb5d0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110494)

  Allocate and initialize a new SAX parser context. If userData is NULL, the parser context will be passed as user data.

  **Result:** the xmlParserCtxt or NULL if memory allocation failed.

  **Call shape [`xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110494):**

  ```lm2
  document\xml\libxml2\xmlNewSAXParserCtxt(input_sax input_userData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.11.0

  If you want support older versions,
  it's best to invoke #xmlNewParserCtxt and set ctxt->sax with
  struct assignment.

  </details>

  **C implementation:** [parserInternals.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3053)

  Source: [parserInternals.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3037) · [parser.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1595) · [LMX adapter: document.lm2:110484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110484)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a77459f22857fce7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109079)

  Create a buffered parser input for the progressive parsing for the input from a file descriptor

  **Result:** the new parser input or NULL

  **Call shape [`xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109079):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFd(input_fd input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlNewInputFromFd.

  The encoding argument is deprecated and should be set to
  XML_CHAR_ENCODING_NONE. The encoding can be changed with
  #xmlSwitchEncoding or #xmlSwitchEncodingName later on.

  </details>

  **C implementation:** [xmlIO.c:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1871)

  Source: [xmlIO.c:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1856) · [xmlIO.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-208) · [LMX adapter: document.lm2:109070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109070)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ce094dd649808e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109328)

  Create a buffered parser input for the progressive parsing of a FILE * buffered C I/O

  **Result:** the new parser input or NULL

  **Call shape [`xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109328):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFile(input_file input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  The encoding argument is deprecated and should be set to
  XML_CHAR_ENCODING_NONE. The encoding can be changed with
  #xmlSwitchEncoding or #xmlSwitchEncodingName later on.

  </details>

  **C implementation:** [xmlIO.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1751)

  Source: [xmlIO.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1736) · [xmlIO.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-205) · [LMX adapter: document.lm2:109319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109319)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_17c3038d03c1ae06).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108891)

  Create a buffered parser input for the progressive parsing of a file Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time. Do an encoding check if enc == XML_CHAR_ENCODING_NONE

  **Result:** the new parser input or NULL

  **Call shape [`xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108891):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFilename(input_URI input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allows the actual function to be overridden with
  #xmlParserInputBufferCreateFilenameDefault.

  deprecated: Use #xmlNewInputFromUrl.

  </details>

  **C implementation:** [xmlIO.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1595)

  Source: [xmlIO.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1579) · [xmlIO.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-201) · [LMX adapter: document.lm2:108880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108880)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6e2fb028737d565).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121465)

  Registers a callback for URI input file handling

  **Result:** the old value of the registration function

  **Call shape [`xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121465):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateFilenameDefault(input_func)
  ```

  <a id="worked-capi_029187799f4659ad"></a>
  **LMX example · `xmlParserInputBufferCreateFilenameDefault`**

  Collect the inputs of `xmlParserInputBufferCreateFilenameDefault` in one method description.

  ```lm2
  ReadXmlParserInputBufferCreateFilenameDefault:
      document\xml\libxml2\xmlParserInputBufferCreateFilenameFunc: func
      return: document\xml\libxml2\xmlParserInputBufferCreateFilenameFunc
      run:
          return: document\xml\libxml2\xmlParserInputBufferCreateFilenameDefault(func)
  ```

  Calling `run` yields a `xmlParserInputBufferCreateFilenameFunc` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlCtxtSetResourceLoader or similar functions.

  </details>

  **C implementation:** [xmlIO.c:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2174)

  Source: [xmlIO.c:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2165) · [xmlIO.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-383) · [LMX adapter: document.lm2:121458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121458)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_029187799f4659ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116686)

  Create a buffered parser input for the progressive parsing for the input from an I/O handler

  **Result:** the new parser input or NULL

  **Call shape [`xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116686):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateIO(input_ioread input_ioclose input_ioctx input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlNewInputFromIO.

  The encoding argument is deprecated and should be set to
  XML_CHAR_ENCODING_NONE. The encoding can be changed with
  #xmlSwitchEncoding or #xmlSwitchEncodingName later on.

  </details>

  **C implementation:** [xmlIO.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2115)

  Source: [xmlIO.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2098) · [xmlIO.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-217) · [LMX adapter: document.lm2:116673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116673)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_255bf2c48dd7641e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L108685)

  Create a parser input buffer for parsing from a memory area.

  **Result:** the new parser input or NULL in case of error.

  **Call shape [`xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L108685):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateMem(input_mem input_size input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlNewInputFromMemory.

  This function makes a copy of the whole input buffer. If you are sure
  that the contents of the buffer will remain valid until the document
  was parsed, you can avoid the copy by using
  #xmlParserInputBufferCreateStatic.

  The encoding argument is deprecated and should be set to
  XML_CHAR_ENCODING_NONE. The encoding can be changed with
  #xmlSwitchEncoding or #xmlSwitchEncodingName later on.

  </details>

  **C implementation:** [xmlIO.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1997)

  Source: [xmlIO.c:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1977) · [xmlIO.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-211) · [LMX adapter: document.lm2:108674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c326af8f7db16ae3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L108694)

  Create a parser input buffer for parsing from a memory area.

  **Result:** the new parser input or NULL in case of error.

  **Call shape [`xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L108694):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferCreateStatic(input_mem input_size input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlNewInputFromMemory.

  This functions assumes that the contents of the input buffer remain
  valid until the document was parsed. Use #xmlParserInputBufferCreateMem
  otherwise.

  The encoding argument is deprecated and should be set to
  XML_CHAR_ENCODING_NONE. The encoding can be changed with
  #xmlSwitchEncoding or #xmlSwitchEncodingName later on.

  </details>

  **C implementation:** [xmlIO.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2023)

  Source: [xmlIO.c:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2004) · [xmlIO.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-214) · [LMX adapter: document.lm2:108674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91011754c7adca40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L114408)

  Grow up the content of the input buffer, the old data are preserved This routine handle the I18N transcoding to internal UTF-8 This routine is used when operating the parser in normal (pull) mode

  **Result:** the number of chars read and stored in the buffer, or -1
  in case of error.

  **Call shape [`xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L114408):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferGrow(input_in input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2290)

  Source: [xmlIO.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2277) · [xmlIO.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-227) · [LMX adapter: document.lm2:114398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114398)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ac8f86d4b9abbfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L114433)

  Push the content of the arry in the input buffer This routine handle the I18N transcoding to internal UTF-8 This is used when operating the parser in progressive (push) mode.

  **Result:** the number of chars read and stored in the buffer, or -1
  in case of error.

  **Call shape [`xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L114433):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferPush(input_in input_len input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2222)

  Source: [xmlIO.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2208) · [xmlIO.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-231) · [LMX adapter: document.lm2:114421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114421)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_773fe6fafe523cc9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L114416)

  Same as #xmlParserInputBufferGrow.

  **Result:** the number of chars read and stored in the buffer, or -1
  in case of error.

  **Call shape [`xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L114416):**

  ```lm2
  document\xml\libxml2\xmlParserInputBufferRead(input_in input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2377)

  Source: [xmlIO.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2366) · [xmlIO.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-223) · [LMX adapter: document.lm2:114398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114398)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a23be77ad9709db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L114461)

  This function increase the input for the parser. It tries to preserve pointers to the input buffer, and keep already read data

  **Result:** the amount of char read, or -1 in case of error, 0 indicate the
  end of this entity

  **Call shape [`xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L114461):**

  ```lm2
  document\xml\libxml2\xmlParserInputGrow(input_in input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-710)

  Source: [parserInternals.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-698) · [parser.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1398) · [LMX adapter: document.lm2:114451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114451)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d91fccfdbad40026).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L114447)

  Input functions

  **Call shape [`xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L114447):**

  ```lm2
  document\xml\libxml2\xmlParserInputRead(input_in input_len)
  ```

  **C implementation:** [parserInternals.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-605)

  Source: [parser.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1390) · [LMX adapter: document.lm2:114438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114438) · [parser.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1395) · [LMX adapter: document.lm2:114438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114438)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_249ee86a49156b47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L119448)

  This function removes used input for the parser.

  **Call shape [`xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L119448):**

  ```lm2
  document\xml\libxml2\xmlParserInputShrink(input_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-779)

  Source: [parserInternals.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-771) · [parserInternals.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-539) · [LMX adapter: document.lm2:119442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_328781b95db59142).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121476)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121476):**

  ```lm2
  document\xml\libxml2\xmlThrDefParserInputBufferCreateFilenameDefault(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Call #xmlParserInputBufferCreateFilenameDefault
  in each thread.

  </details>

  **C implementation:** [globals.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1117)

  Source: [globals.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1107) · [xmlIO.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-394) · [LMX adapter: document.lm2:121469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121469)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_48a7c81387b4c0ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Parsing complete sources and chunks

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\xml\xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L107272)

  Parse a File, producing a xml_doc

  **Result:** Any errors found during parsing.

  **Call shape [`apr_xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L107272):**

  ```lm2
  document\xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
  ```

  **C implementation:** [apr_xml.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-534)

  Source: [apr_xml.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-217) · [LMX adapter: document.lm2:107256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107256) · [apr_xml.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-227) · [LMX adapter: document.lm2:107256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107256)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_36e7bcad6e0d9fe8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L112284)

  Parse a well-balanced chunk of an XML document called by the parser The allowed sequence for the Well Balanced Chunk is the one defined by the content production in the XML grammar:

  **Result:** 0 if the chunk is well balanced, -1 in case of args problem and
  the parser error code otherwise

  **Call shape [`xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L112284):**

  ```lm2
  document\xml\libxml2\xmlParseBalancedChunkMemory(input_doc input_sax input_user_data input_depth input_string input_lst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  [43] content ::= (element | CharData | Reference | CDSect | PI |
  Comment)*

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  </details>

  **C implementation:** [parser.c:12019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12019)

  Source: [parser.c:11996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11996) · [parser.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1551) · [LMX adapter: document.lm2:112266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8d6ee9c04d019c9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L112308)

  Parse a well-balanced chunk of an XML document

  **Result:** 0 if the chunk is well balanced, or thehe parser error code
  otherwise.

  **Call shape [`xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L112308):**

  ```lm2
  document\xml\libxml2\xmlParseBalancedChunkMemoryRecover(input_doc input_sax input_user_data input_depth input_string input_lst input_recover)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allowed sequence for the Well Balanced Chunk is the one defined by
  the content production in the XML grammar:

  [43] content ::= (element | CharData | Reference | CDSect | PI |
  Comment)*

  In case recover is set to 1, the nodelist will not be empty even if
  the parsed chunk is not well balanced, assuming the parsing succeeded to
  some extent.

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  </details>

  **C implementation:** [parser.c:12271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12271)

  Source: [parser.c:12244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12244) · [parser.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1566) · [LMX adapter: document.lm2:112289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112289)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ceb9c5952b34456c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L113626)

  Parse a chunk of memory in push parser mode.

  **Result:** an xmlParserErrors code (0 on success).

  **Call shape [`xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L113626):**

  ```lm2
  document\xml\libxml2\xmlParseChunk(input_ctxt input_chunk input_size input_terminate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assumes that the parser context was initialized with
  #xmlCreatePushParserCtxt.

  The last chunk, which will often be empty, must be marked with
  the `terminate` flag. With the default SAX callbacks, the resulting
  document will be available in ctxt->myDoc. This pointer will not
  be freed when calling #xmlFreeParserCtxt and must be freed by the
  caller. If the document isn't well-formed, it will still be returned
  in ctxt->myDoc.

  As an exception, #xmlCtxtResetPush will free the document in
  ctxt->myDoc. So ctxt->myDoc should be set to NULL after extracting
  the document.

  Since 2.14.0, #xmlCtxtGetDocument can be used to retrieve the
  result document.

  </details>

  **C implementation:** [parser.c:11274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11274)

  Source: [parser.c:11247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11247) · [parser.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1625) · [LMX adapter: document.lm2:113614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113614)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_22319693fbff3cb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L117499)

  Basic parsing Interfaces

  **Result:** the resulting document tree

  **Call shape [`xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L117499):**

  ```lm2
  document\xml\libxml2\xmlParseDoc(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse an XML in-memory document and build a tree.

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlReadDoc.

  </details>

  **C implementation:** [parser.c:13018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13018)

  Source: [parser.c:13005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13005) · [parser.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1401) · [LMX adapter: document.lm2:117492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117492)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_18bc299459598d7a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L119033)

  Parse a DOCTYPE declaration

  **Call shape [`xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L119033):**

  ```lm2
  document\xml\libxml2\xmlParseDocTypeDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [28] doctypedecl ::= '<!DOCTYPE' S Name (S ExternalID)? S?
  ('[' (markupdecl | PEReference | S)* ']' S?)? '>'

  [ VC: Root Element Type ]
  The Name in the document type declaration must match the element
  type of the root element.

  </details>

  **C implementation:** [parser.c:7971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7971)

  Source: [parser.c:7955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7955) · [parserInternals.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-434) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3f6addf2fab354d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L119168)

  Less common routines and SAX interfaces

  **Result:** 0, -1 in case of error.

  **Call shape [`xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L119168):**

  ```lm2
  document\xml\libxml2\xmlParseDocument(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse an XML document and invoke the SAX handlers. This is useful
  if you're only interested in custom SAX callbacks. If you want a
  document tree, use #xmlCtxtParseDocument.

  </details>

  **C implementation:** [parser.c:10418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10418)

  Source: [parser.c:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10408) · [parser.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1465) · [LMX adapter: document.lm2:119121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_288d421a26e79d05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L108004)

  Parse an XML file and build a tree. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time.

  **Result:** the resulting document tree if the file was wellformed,
  NULL otherwise.

  **Call shape [`xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L108004):**

  ```lm2
  document\xml\libxml2\xmlParseFile(input_filename)
  ```

  <a id="worked-capi_a1d43ad08f523e3c"></a>
  **LMX example · `xmlParseFile`**

  Save the address returned by `xmlParseFile` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlDoc: address := document\xml\libxml2\xmlParseFile(filename)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlReadFile.

  </details>

  **C implementation:** [parser.c:12615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12615)

  Source: [parser.c:12600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12600) · [parser.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1408) · [LMX adapter: document.lm2:107996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1d43ad08f523e3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L108506)

  Parse an XML in-memory block and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L108506):**

  ```lm2
  document\xml\libxml2\xmlParseMemory(input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlReadMemory.

  </details>

  **C implementation:** [parser.c:12853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12853)

  Source: [parser.c:12840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12840) · [parser.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1410) · [LMX adapter: document.lm2:108497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108497)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21d6a658ecffcfbd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L109867)

  Convenience function to parse an XML document from a zero-terminated string.

  **Result:** the resulting document tree

  **Call shape [`xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L109867):**

  ```lm2
  document\xml\libxml2\xmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlCtxtReadDoc for details.

  </details>

  **C implementation:** [parser.c:13406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13406)

  Source: [parser.c:13393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13393) · [parser.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1984) · [LMX adapter: document.lm2:109855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45388286e6f224c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L108989)

  Parse an XML from a file descriptor and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L108989):**

  ```lm2
  document\xml\libxml2\xmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlCtxtReadFd for details.

  NOTE that the file descriptor will not be closed when the
  context is freed or reset.

  </details>

  **C implementation:** [parser.c:13530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13530)

  Source: [parser.c:13515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13515) · [parser.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1999) · [LMX adapter: document.lm2:108977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f47d8fafcd2f5c79).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L108358)

  Convenience function to parse an XML file from the filesystem or a global, user-defined resource loader.

  **Result:** the resulting document tree

  **Call shape [`xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L108358):**

  ```lm2
  document\xml\libxml2\xmlReadFile(input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a "-" filename is passed, the function will read from stdin.
  This feature is potentially insecure and might be removed from
  later versions.

  See #xmlCtxtReadFile for details.

  </details>

  **C implementation:** [parser.c:13445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13445)

  Source: [parser.c:13429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13429) · [parser.h:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1989) · [LMX adapter: document.lm2:108348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55e741b9a069731c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L116647)

  Parse an XML document from I/O functions and context and build a tree.

  **Result:** the resulting document tree

  **Call shape [`xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L116647):**

  ```lm2
  document\xml\libxml2\xmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlCtxtReadIO for details.

  </details>

  **C implementation:** [parser.c:13565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13565)

  Source: [parser.c:13551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13551) · [parser.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2004) · [LMX adapter: document.lm2:116631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116631)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e07d333cda9bde2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L108616)

  Parse an XML in-memory document and build a tree. The input buffer must not contain a terminating null byte.

  **Result:** the resulting document tree

  **Call shape [`xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L108616):**

  ```lm2
  document\xml\libxml2\xmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlCtxtReadMemory for details.

  </details>

  **C implementation:** [parser.c:13489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13489)

  Source: [parser.c:13475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-13475) · [parser.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1993) · [LMX adapter: document.lm2:108602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108602)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fd3577d9439e6cd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

  <a id="scenario-more_data_libxml_attribute"></a>
  **Read an XML attribute from memory**

  Parse a bounded XML buffer and read the rate attribute of its sensor root. XML_PARSE_NONET disables network loading of external resources during parsing.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_libxml2.lm2"

  LibxmlAttribute:
      return: int
      run:
          []char: input := "<sensor rate='42'/>\0"
          @document\xml\libxml2\xmlDoc: xmlDocument := document\xml\xmlReadMemory(@input[0], (cast: (int) Standard\strlen(@input[0])), "sensor.xml", 0, LibxmlNative\XML_PARSE_NONET())
          Standard\assert(xmlDocument != 0)
          @document\xml\libxml2\xmlNode: root := document\xml\xmlDocGetRootElement(xmlDocument)
          Standard\assert(root != 0 && document\xml\xmlStrEqual(root\name, (cast: (const: @document\xml\libxml2\xmlChar) "sensor")))
          @document\xml\libxml2\xmlChar: rate := document\xml\xmlGetProp(root, (cast: (const: @document\xml\libxml2\xmlChar) "rate"))
          Standard\assert(rate != 0 && document\xml\xmlStrEqual(rate, (cast: (const: @document\xml\libxml2\xmlChar) "42")))
          LibxmlNative\freeString(rate)
          document\xml\xmlFreeDoc(xmlDocument)
          Standard\puts("XML sensor rate: 42")
          return: 0
  ```

  Verify the root name and value 42. xmlGetProp returns a separately allocated string; release it before the document tree.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libxml_attribute.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libxml_attribute.lm3&lang=en&ref=main#line-1)

### SAX events

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `cur`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `filename`, `buffer`, `size`, `len`, `URI` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `name`, `data`, `len`, `localname`, `prefix`, `URI`, `publicId`, `systemId` | Syntax-event data: name/namespace, text and length or attribute/namespace arrays with their counts. |

- [`document\xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L116826)

  Initialize the default SAX2 handler

  **Call shape [`xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L116826):**

  ```lm2
  document\xml\libxml2\xmlDefaultSAXHandlerInit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is a no-op. Call #xmlInitParser to
  initialize the library.

  </details>

  **C implementation:** [SAX2.c:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2785)

  Source: [SAX2.c:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2777) · [SAX2.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-169) · [LMX adapter: document.lm2:116791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9cdd0b2fd2e71cef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L109602)

  An attribute definition has been parsed

  **Call shape [`xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L109602):**

  ```lm2
  document\xml\libxml2\xmlSAX2AttributeDecl(input_ctx input_elem input_fullname input_type input_def input_defaultValue input_tree)
  ```

  **C implementation:** [SAX2.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-614)

  Source: [SAX2.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-602) · [SAX2.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-73) · [LMX adapter: document.lm2:109587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109587)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c84f8c462134ce35).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L109506)

  called when a pcdata block has been parsed

  **Call shape [`xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L109506):**

  ```lm2
  document\xml\libxml2\xmlSAX2CDataBlock(input_ctx input_value input_len)
  ```

  **C implementation:** [SAX2.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2679)

  Source: [SAX2.c:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2671) · [SAX2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-144) · [LMX adapter: document.lm2:109497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109497)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16ca3f2e3cc30747).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L109486)

  receiving some chars from the parser.

  **Call shape [`xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L109486):**

  ```lm2
  document\xml\libxml2\xmlSAX2Characters(input_ctx input_ch input_len)
  ```

  **C implementation:** [SAX2.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2605)

  Source: [SAX2.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2597) · [SAX2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-129) · [LMX adapter: document.lm2:109477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2884f0b5e6900a03).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L109462)

  A #xmlSAX2Comment has been parsed.

  **Call shape [`xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L109462):**

  ```lm2
  document\xml\libxml2\xmlSAX2Comment(input_ctx input_value)
  ```

  **C implementation:** [SAX2.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2655)

  Source: [SAX2.c:2648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2648) · [SAX2.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-141) · [LMX adapter: document.lm2:109455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109455)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9bd299b46488aa61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L109541)

  An element definition has been parsed

  **Call shape [`xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L109541):**

  ```lm2
  document\xml\libxml2\xmlSAX2ElementDecl(input_ctx input_name input_type input_content)
  ```

  **C implementation:** [SAX2.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-675)

  Source: [SAX2.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-666) · [SAX2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-81) · [LMX adapter: document.lm2:109530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4a15997001572432).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L117308)

  called when the document end has been detected.

  **Call shape [`xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L117308):**

  ```lm2
  document\xml\libxml2\xmlSAX2EndDocument(input_ctx)
  ```

  **C implementation:** [SAX2.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-842)

  Source: [SAX2.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-836) · [SAX2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-100) · [LMX adapter: document.lm2:117297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2773a702b8ac3fb3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L109419)

  **Call shape [`xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L109419):**

  ```lm2
  document\xml\libxml2\xmlSAX2EndElement(input_ctx input_name)
  ```

  **C implementation:** [SAX2.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-1747)

  Source: [SAX2.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-108) · [LMX adapter: document.lm2:109412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_462ad1d6b0014bd8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L109615)

  **Call shape [`xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L109615):**

  ```lm2
  document\xml\libxml2\xmlSAX2EndElementNs(input_ctx input_localname input_prefix input_URI)
  ```

  **C implementation:** [SAX2.c:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2417)

  Source: [SAX2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-121) · [LMX adapter: document.lm2:109607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109607)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2c95ba77a451601).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109628)

  Callback on external subset declaration.

  **Call shape [`xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109628):**

  ```lm2
  document\xml\libxml2\xmlSAX2ExternalSubset(input_ctx input_name input_publicId input_systemId)
  ```

  **C implementation:** [SAX2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-272)

  Source: [SAX2.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-263) · [SAX2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-50) · [LMX adapter: document.lm2:109619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109619)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fe867711b829aee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L117210)

  Provide the column number of the current parsing point.

  **Result:** an int

  **Call shape [`xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L117210):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetColumnNumber(input_ctx)
  ```

  **C implementation:** [SAX2.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-182)

  Source: [SAX2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-175) · [SAX2.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-35) · [LMX adapter: document.lm2:117203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3590593f0b3691eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L117217)

  Provide the line number of the current parsing point.

  **Result:** an int

  **Call shape [`xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L117217):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetLineNumber(input_ctx)
  ```

  <a id="worked-capi_bce850cf11405c1f"></a>
  **LMX example · `xmlSAX2GetLineNumber`**

  Compare the result of `xmlSAX2GetLineNumber` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := document\xml\libxml2\xmlSAX2GetLineNumber(ctx)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [SAX2.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-168)

  Source: [SAX2.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-161) · [SAX2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-33) · [LMX adapter: document.lm2:117203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bce850cf11405c1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L117275)

  **Call shape [`xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L117275):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetPublicId(input_ctx)
  ```

  **C implementation:** [SAX2.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-140)

  Source: [SAX2.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-25) · [LMX adapter: document.lm2:117270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5aa9728af4370530).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L117282)

  Provides the system ID, basically URL or filename e.g. http://www.sgmlsource.com/dtds/memo.dtd

  **Result:** a xmlChar *

  **Call shape [`xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L117282):**

  ```lm2
  document\xml\libxml2\xmlSAX2GetSystemId(input_ctx)
  ```

  **C implementation:** [SAX2.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-154)

  Source: [SAX2.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-146) · [SAX2.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-27) · [LMX adapter: document.lm2:117270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_46fae306a6c4655c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117224)

  Does this document has an external subset

  **Result:** 1 if true

  **Call shape [`xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117224):**

  ```lm2
  document\xml\libxml2\xmlSAX2HasExternalSubset(input_ctx)
  ```

  **C implementation:** [SAX2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-224)

  Source: [SAX2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-217) · [SAX2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-42) · [LMX adapter: document.lm2:117203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb076e4e487e916c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117231)

  Does this document has an internal subset

  **Result:** 1 if true

  **Call shape [`xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L117231):**

  ```lm2
  document\xml\libxml2\xmlSAX2HasInternalSubset(input_ctx)
  ```

  **C implementation:** [SAX2.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-210)

  Source: [SAX2.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-203) · [SAX2.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-40) · [LMX adapter: document.lm2:117203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8e12b6f8a12e3152).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L109493)

  **Call shape [`xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L109493):**

  ```lm2
  document\xml\libxml2\xmlSAX2IgnorableWhitespace(input_ctx input_ch input_len)
  ```

  **C implementation:** [SAX2.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2619)

  Source: [SAX2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-133) · [LMX adapter: document.lm2:109477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76703f33439477a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L114757)

  Initialize the default XML SAX2 handler

  **Call shape [`xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L114757):**

  ```lm2
  document\xml\libxml2\xmlSAX2InitDefaultSAXHandler(input_hdlr input_warning)
  ```

  **C implementation:** [SAX2.c:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2767)

  Source: [SAX2.c:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2760) · [SAX2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-158) · [LMX adapter: document.lm2:114750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a1ab7585f579948).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L119617)

  Initialize the default HTML SAX2 handler

  **Call shape [`xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L119617):**

  ```lm2
  document\xml\libxml2\xmlSAX2InitHtmlDefaultSAXHandler(input_hdlr)
  ```

  **C implementation:** [SAX2.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2797)

  Source: [SAX2.c:2791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2791) · [SAX2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-162) · [LMX adapter: document.lm2:119612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119612)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2bebeb4124c5b1a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109637)

  Callback on internal subset declaration.

  **Call shape [`xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L109637):**

  ```lm2
  document\xml\libxml2\xmlSAX2InternalSubset(input_ctx input_name input_publicId input_systemId)
  ```

  **C implementation:** [SAX2.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-240)

  Source: [SAX2.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-231) · [SAX2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-45) · [LMX adapter: document.lm2:109619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109619)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_702faf2738add466).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L117238)

  Is this document tagged standalone ?

  **Result:** 1 if true

  **Call shape [`xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L117238):**

  ```lm2
  document\xml\libxml2\xmlSAX2IsStandalone(input_ctx)
  ```

  **C implementation:** [SAX2.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-196)

  Source: [SAX2.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-189) · [SAX2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-38) · [LMX adapter: document.lm2:117203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117203)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef1057aa326b2232).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L109582)

  A processing instruction has been parsed.

  **Call shape [`xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L109582):**

  ```lm2
  document\xml\libxml2\xmlSAX2ProcessingInstruction(input_ctx input_target input_data)
  ```

  **C implementation:** [SAX2.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2631)

  Source: [SAX2.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2623) · [SAX2.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-137) · [LMX adapter: document.lm2:109574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109574)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b860efe2f0ee57dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L109451)

  called when an entity #xmlSAX2Reference is detected.

  **Call shape [`xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L109451):**

  ```lm2
  document\xml\libxml2\xmlSAX2Reference(input_ctx input_name)
  ```

  **C implementation:** [SAX2.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2447)

  Source: [SAX2.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2440) · [SAX2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-126) · [LMX adapter: document.lm2:109444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79a068aaa8f11012).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L109711)

  **Call shape [`xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L109711):**

  ```lm2
  document\xml\libxml2\xmlSAX2SetDocumentLocator(input_ctx input_loc)
  ```

  **C implementation:** [SAX2.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-782)

  Source: [SAX2.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-29) · [LMX adapter: document.lm2:109705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ade1896d5c42f194).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L117314)

  called when the document start being processed.

  **Call shape [`xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L117314):**

  ```lm2
  document\xml\libxml2\xmlSAX2StartDocument(input_ctx)
  ```

  **C implementation:** [SAX2.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-792)

  Source: [SAX2.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-786) · [SAX2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-98) · [LMX adapter: document.lm2:117297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad97a0ad3060c042).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L109700)

  Called when an opening tag has been processed.

  **Call shape [`xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L109700):**

  ```lm2
  document\xml\libxml2\xmlSAX2StartElement(input_ctx input_fullname input_atts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't call this function directly.

  Used for HTML and SAX1.

  </details>

  **C implementation:** [SAX2.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-1713)

  Source: [SAX2.c:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-1701) · [SAX2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-103) · [LMX adapter: document.lm2:109690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109690)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3778c790fea0841a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L109670)

  SAX2 callback when an element start has been detected by the parser. It provides the namespace information for the element, as well as the new namespace declarations on the element.

  **Call shape [`xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L109670):**

  ```lm2
  document\xml\libxml2\xmlSAX2StartElementNs(input_ctx input_localname input_prefix input_URI input_nb_namespaces input_namespaces input_nb_attributes input_nb_defaulted input_attributes)
  ```

  **C implementation:** [SAX2.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2146)

  Source: [SAX2.c:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2129) · [SAX2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-111) · [LMX adapter: document.lm2:109651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c83bdf06a4b8eaf3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L108284)

  Has no effect.

  **Result:** 2 in case of success and -1 in case of error.

  **Call shape [`xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L108284):**

  ```lm2
  document\xml\libxml2\xmlSAXDefaultVersion(input_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use parser option XML_PARSE_SAX1.

  </details>

  **C implementation:** [SAX2.c:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2694)

  Source: [SAX2.c:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2685) · [SAX2.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-151) · [LMX adapter: document.lm2:108277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0f70771d833b558a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L114851)

  Parse an XML in-memory document and build a tree. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L114851):**

  ```lm2
  document\xml\libxml2\xmlSAXParseDoc(input_sax input_cur input_recovery)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadDoc.

  </details>

  **C implementation:** [parser.c:12975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12975)

  Source: [parser.c:12957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12957) · [parser.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1487) · [LMX adapter: document.lm2:114839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114839)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_340bdafd4a3aa3a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L114674)

  Parse an XML file and build a tree. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L114674):**

  ```lm2
  document\xml\libxml2\xmlSAXParseFile(input_sax input_filename input_recovery)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadFile.

  </details>

  **C implementation:** [parser.c:12576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12576)

  Source: [parser.c:12557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12557) · [parser.h:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1505) · [LMX adapter: document.lm2:114661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114661)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_958dfeeeb90f4e54).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L114732)

  Parse an XML file and build a tree. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L114732):**

  ```lm2
  document\xml\libxml2\xmlSAXParseFileWithData(input_sax input_filename input_recovery input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadFile.

  User data (void *) is stored within the parser context in the
  context's _private member, so it is available nearly everywhere in libxml

  </details>

  **C implementation:** [parser.c:12527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12527)

  Source: [parser.c:12504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12504) · [parser.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1510) · [LMX adapter: document.lm2:114717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114717)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37a81fd77de5657e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114692)

  Parse an XML in-memory block and use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114692):**

  ```lm2
  document\xml\libxml2\xmlSAXParseMemory(input_sax input_buffer input_size input_recovery)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadMemory.

  </details>

  **C implementation:** [parser.c:12835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12835)

  Source: [parser.c:12817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12817) · [parser.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1492) · [LMX adapter: document.lm2:114679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114679)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c723d5ae2aaf4b37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L114712)

  Parse an XML in-memory block and use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree

  **Call shape [`xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L114712):**

  ```lm2
  document\xml\libxml2\xmlSAXParseMemoryWithData(input_sax input_buffer input_size input_recovery input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadMemory.

  User data (void *) is stored within the parser context in the
  context's _private member, so it is available nearly everywhere in libxml

  </details>

  **C implementation:** [parser.c:12786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12786)

  Source: [parser.c:12763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12763) · [parser.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1498) · [LMX adapter: document.lm2:114697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114697)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_51d15bb60bc44508).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L114774)

  Parse an XML file and call the given SAX handler routines. Automatic support for ZLIB/Compress compressed document is provided

  **Result:** 0 in case of success or a error number otherwise

  **Call shape [`xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L114774):**

  ```lm2
  document\xml\libxml2\xmlSAXUserParseFile(input_sax input_user_data input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadFile.

  </details>

  **C implementation:** [parser.c:12685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12685)

  Source: [parser.c:12670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12670) · [parser.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1476) · [LMX adapter: document.lm2:114762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd33c78b4fa9750f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114792)

  Parse an XML in-memory buffer and call the given SAX handler routines.

  **Result:** 0 in case of success or a error number otherwise

  **Call shape [`xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L114792):**

  ```lm2
  document\xml\libxml2\xmlSAXUserParseMemory(input_sax input_user_data input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT.

  deprecated: Use #xmlNewSAXParserCtxt and #xmlCtxtReadMemory.

  </details>

  **C implementation:** [parser.c:12890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12890)

  Source: [parser.c:12876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12876) · [parser.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1481) · [LMX adapter: document.lm2:114779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12c51bd54b9b3a4a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L114746)

  Initialize the default XML SAX handler according to the version

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L114746):**

  ```lm2
  document\xml\libxml2\xmlSAXVersion(input_hdlr input_version)
  ```

  **C implementation:** [SAX2.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2710)

  Source: [SAX2.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2702) · [SAX2.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-155) · [LMX adapter: document.lm2:114737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114737)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_03fa19314b0c7737).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Parsing XML syntax components

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `len`, `filename`, `options` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Syntax-event data: name/namespace, text and length or attribute/namespace arrays with their counts. |

- [`document\xml\xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L113973)

  Really core function shared with HTML parser.

  **Result:** the current char value and its length

  **Call shape [`xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L113973):**

  ```lm2
  document\xml\libxml2\xmlCurrentChar(input_ctxt input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The current char value, if using UTF-8 this may actually span multiple
  bytes in the input buffer. Implement the end of line normalization:

  deprecated: Internal function, do not use.

  2.11 End-of-Line Handling

  Wherever an external parsed entity or the literal entity value
  of an internal parsed entity contains either the literal two-character
  sequence "#xD#xA" or a standalone literal \#xD, an XML processor
  must pass to the application the single character \#xA.
  This behavior can conveniently be produced by normalizing all
  line breaks to \#xA on input, before parsing.)

  </details>

  **C implementation:** [parserInternals.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-924)

  Source: [parserInternals.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-903) · [parserInternals.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-523) · [LMX adapter: document.lm2:113964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113964)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b77e1fd73bedeb4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L119009)

  Skip to the next char input char.

  **Call shape [`xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L119009):**

  ```lm2
  document\xml\libxml2\xmlNextChar(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, do not use.

  </details>

  **C implementation:** [parserInternals.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-817)

  Source: [parserInternals.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-808) · [parserInternals.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-537) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68acf4430ea3d35d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L119235)

  Parse a value for an attribute

  **Result:** the AttValue parsed or NULL. The value has to be freed by the
  caller.

  **Call shape [`xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L119235):**

  ```lm2
  document\xml\libxml2\xmlParseAttValue(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a value for an attribute

  Note: the parser won't do substitution of entities here, this will be handled later in #xmlStringGetNodeList

  deprecated: Internal function, don't use.

  [10] AttValue ::= '"' ([^<&"] | Reference)* '"' |
  "'" ([^<&'] | Reference)* "'"

  3.3.3 Attribute-Value Normalization:

  Before the value of an attribute is passed to the application or
  checked for validity, the XML processor must normalize it as follows:

  - a character reference is processed by appending the referenced
  character to the attribute value
  - an entity reference is processed by recursively processing the
  replacement text of the entity
  - a whitespace character (\#x20, \#xD, \#xA, \#x9) is processed by
  appending \#x20 to the normalized value, except that only a single
  \#x20 is appended for a "#xD#xA" sequence that is part of an external
  parsed entity or the literal entity value of an internal parsed entity
  - other characters are processed by appending them to the normalized value

  If the declared value is not CDATA, then the XML processor must further
  process the normalized attribute value by discarding any leading and
  trailing space (\#x20) characters, and by replacing sequences of space
  (\#x20) characters by a single space (\#x20) character.
  All attributes for which no declaration has been read should be treated
  by a non-validating parser as if declared CDATA.

  </details>

  **C implementation:** [parser.c:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4333)

  Source: [parser.c:4296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4296) · [parserInternals.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-347) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_032d802dcc9febf4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L114029)

  Parse an attribute

  **Result:** the attribute name, and the value in *value.

  **Call shape [`xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L114029):**

  ```lm2
  document\xml\libxml2\xmlParseAttribute(input_ctxt input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [41] Attribute ::= Name Eq AttValue

  [ WFC: No External Entity References ]
  Attribute values cannot contain direct or indirect entity references
  to external entities.

  [ WFC: No < in Attribute Values ]
  The replacement text of any entity referred to directly or indirectly in
  an attribute value (other than "<") must not contain a <.

  [ VC: Attribute Value Type ]
  The attribute must have been declared; the value must be of the type
  declared for it.

  [25] Eq ::= S? '=' S?

  With namespace:

  [NS 11] Attribute ::= QName Eq AttValue

  Also the case QName == xmlns:??? is handled independently as a namespace
  definition.

  </details>

  **C implementation:** [parser.c:8127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-8127)

  Source: [parser.c:8093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-8093) · [parserInternals.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-438) · [LMX adapter: document.lm2:114020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114020)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aebcccbcb0fbaf5b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L119015)

  Parse an attribute list declaration for an element. Always consumes '<!'.

  **Call shape [`xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L119015):**

  ```lm2
  document\xml\libxml2\xmlParseAttributeListDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [52] AttlistDecl ::= '<!ATTLIST' S Name AttDef* S? '>'

  [53] AttDef ::= S Name S AttType S DefaultDecl

  </details>

  **C implementation:** [parser.c:5999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5999)

  Source: [parser.c:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5988) · [parserInternals.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-398) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a473602a9e6a58a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L114060)

  Parse the Attribute list def for an element

  **Result:** the attribute type

  **Call shape [`xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L114060):**

  ```lm2
  document\xml\libxml2\xmlParseAttributeType(input_ctxt input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [54] AttType ::= StringType | TokenizedType | EnumeratedType

  [55] StringType ::= 'CDATA'

  [56] TokenizedType ::= 'ID' | 'IDREF' | 'IDREFS' | 'ENTITY' |
  'ENTITIES' | 'NMTOKEN' | 'NMTOKENS'

  Validity constraints for attribute values syntax are checked in
  #xmlValidateAttributeValue

  [ VC: ID ]
  Values of type ID must match the Name production. A name must not
  appear more than once in an XML document as a value of this type;
  i.e., ID values must uniquely identify the elements which bear them.

  [ VC: One ID per Element Type ]
  No element type may have more than one ID attribute specified.

  [ VC: ID Attribute Default ]
  An ID attribute must have a declared default of \#IMPLIED or \#REQUIRED.

  [ VC: IDREF ]
  Values of type IDREF must match the Name production, and values
  of type IDREFS must match Names; each IDREF Name must match the value
  of an ID attribute on some element in the XML document; i.e. IDREF
  values must match the value of some ID attribute.

  [ VC: Entity Name ]
  Values of type ENTITY must match the Name production, values
  of type ENTITIES must match Names; each Entity Name must match the
  name of an unparsed entity declared in the DTD.

  [ VC: Name Token ]
  Values of type NMTOKEN must match the Nmtoken production; values
  of type NMTOKENS must match Nmtokens.

  </details>

  **C implementation:** [parser.c:5959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5959)

  Source: [parser.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5913) · [parserInternals.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-394) · [LMX adapter: document.lm2:114051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114051)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c8d0103028b3ac22).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L119021)

  Parse escaped pure raw content. Always consumes '<!['.

  **Call shape [`xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L119021):**

  ```lm2
  document\xml\libxml2\xmlParseCDSect(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [18] CDSect ::= CDStart CData CDEnd

  [19] CDStart ::= '<![CDATA['

  [20] Data ::= (Char* - (Char* ']]>' Char*))

  [21] CDEnd ::= ']]>'

  </details>

  **C implementation:** [parser.c:9480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9480)

  Source: [parser.c:9465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9465) · [parserInternals.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-449) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2e9c2dc953020b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L113639)

  **Call shape [`xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L113639):**

  ```lm2
  document\xml\libxml2\xmlParseCharData(input_ctxt input_cdata)
  ```

  **C implementation:** [parser.c:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4765)

  Source: [parserInternals.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-356) · [LMX adapter: document.lm2:113631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113631)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4afd56e0d682b836).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108050)

  Compare the string to the encoding schemes already known. Note that the comparison is case insensitive accordingly to the section [XML] 4.3.3 Character Encoding in Entities.

  **Result:** one of the xmlCharEncoding values or XML_CHAR_ENCODING_NONE
  if not recognized.

  **Call shape [`xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108050):**

  ```lm2
  document\xml\libxml2\xmlParseCharEncoding(input_name)
  ```

  **C implementation:** [encoding.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-643)

  Source: [encoding.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-633) · [encoding.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-292) · [LMX adapter: document.lm2:108042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108042)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5dd23f32443260f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L118948)

  Parse a numeric character reference. Always consumes '&'.

  **Result:** the value parsed (as an int), 0 in case of error

  **Call shape [`xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L118948):**

  ```lm2
  document\xml\libxml2\xmlParseCharRef(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [66] CharRef ::= '&#' [0-9]+ ';' |
  '&#x' [0-9a-fA-F]+ ';'

  [ WFC: Legal Character ]
  Characters referred to using character references must match the
  production for Char.

  </details>

  **C implementation:** [parser.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2566)

  Source: [parser.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2550) · [parserInternals.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-422) · [LMX adapter: document.lm2:118941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_53c56ad7fe277fbf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L119027)

  Parse an XML (SGML) comment. Always consumes '<!'.

  **Call shape [`xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L119027):**

  ```lm2
  document\xml\libxml2\xmlParseComment(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  The spec says that "For compatibility, the string "--" (double-hyphen)
  must not occur within comments. "

  [15] Comment ::= '<!--' ((Char - '-') | ('-' (Char - '-')))* '-->'

  </details>

  **C implementation:** [parser.c:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4969)

  Source: [parser.c:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4957) · [parserInternals.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-365) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71764fbb3bf78f73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L119419)

  Parse XML element content. This is useful if you're only interested in custom SAX callbacks. If you want a node list, use #xmlCtxtParseContent.

  **Call shape [`xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L119419):**

  ```lm2
  document\xml\libxml2\xmlParseContent(input_ctxt)
  ```

  **C implementation:** [parser.c:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9681)

  Source: [parser.c:9673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9673) · [parserInternals.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-451) · [LMX adapter: document.lm2:119395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c464709cb411a9b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L114016)

  Parse an attribute default declaration

  **Result:** XML_ATTRIBUTE_NONE, XML_ATTRIBUTE_REQUIRED, XML_ATTRIBUTE_IMPLIED
  or XML_ATTRIBUTE_FIXED.

  **Call shape [`xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L114016):**

  ```lm2
  document\xml\libxml2\xmlParseDefaultDecl(input_ctxt input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [60] DefaultDecl ::= '#REQUIRED' | '#IMPLIED' | (('#FIXED' S)? AttValue)

  [ VC: Required Attribute ]
  if the default declaration is the keyword \#REQUIRED, then the
  attribute must be specified for all elements of the type in the
  attribute-list declaration.

  [ VC: Attribute Default Legal ]
  The declared default value must meet the lexical constraints of
  the declared attribute type c.f. #xmlValidateAttributeDecl

  [ VC: Fixed Attribute Default ]
  if an attribute has a default value declared with the \#FIXED
  keyword, instances of that attribute must match the default value.

  [ WFC: No < in Attribute Values ]
  handled in #xmlParseAttValue

  </details>

  **C implementation:** [parser.c:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5699)

  Source: [parser.c:5669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5669) · [parserInternals.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-380) · [LMX adapter: document.lm2:114007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114007)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db49f1411306e706).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L119039)

  Parse an XML element

  **Call shape [`xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L119039):**

  ```lm2
  document\xml\libxml2\xmlParseElement(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [39] element ::= EmptyElemTag | STag content ETag

  [ WFC: Element Type Match ]
  The Name in an element's end-tag must match the element type in the
  start-tag.

  </details>

  **C implementation:** [parser.c:9707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9707)

  Source: [parser.c:9692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9692) · [parserInternals.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-454) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b65a0fe961ca346a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113665)

  Parse the declaration for a Mixed Element content The leading '(' and spaces have been skipped in #xmlParseElementContentDecl

  **Result:** the tree of xmlElementContent describing the element
  hierarchy.

  **Call shape [`xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113665):**

  ```lm2
  document\xml\libxml2\xmlParseElementChildrenContentDecl(input_ctxt input_inputchk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [47] children ::= (choice | seq) ('?' | '*' | '+')?

  [48] cp ::= (Name | choice | seq) ('?' | '*' | '+')?

  [49] choice ::= '(' S? cp ( S? '|' S? cp )* S? ')'

  [50] seq ::= '(' S? cp ( S? ',' S? cp )* S? ')'

  [ VC: Proper Group/PE Nesting ] applies to [49] and [50]
  TODO Parameter-entity replacement text must be properly nested
  with parenthesized groups. That is to say, if either of the
  opening or closing parentheses in a choice, seq, or Mixed
  construct is contained in the replacement text for a parameter
  entity, both must be contained in the same replacement text. For
  interoperability, if a parameter-entity reference appears in a
  choice, seq, or Mixed construct, its replacement text should not
  be empty, and neither the first nor last non-blank character of
  the replacement text should be a connector (| or ,).

  </details>

  **C implementation:** [parser.c:6608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6608)

  Source: [parser.c:6577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6577) · [parserInternals.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-406) · [LMX adapter: document.lm2:113655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113655)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_489b4babbd741b4b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113945)

  Parse the declaration for an Element content either Mixed or Children, the cases EMPTY and ANY are handled directly in #xmlParseElementDecl

  **Result:** an xmlElementTypeVal value or -1 on error

  **Call shape [`xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113945):**

  ```lm2
  document\xml\libxml2\xmlParseElementContentDecl(input_ctxt input_name input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [46] contentspec ::= 'EMPTY' | 'ANY' | Mixed | children

  </details>

  **C implementation:** [parser.c:6628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6628)

  Source: [parser.c:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6613) · [parserInternals.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-411) · [LMX adapter: document.lm2:113933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113933)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ba2bc5fd8a25fab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L118955)

  Parse an element declaration. Always consumes '<!'.

  **Result:** the type of the element, or -1 in case of error

  **Call shape [`xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L118955):**

  ```lm2
  document\xml\libxml2\xmlParseElementDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [45] elementdecl ::= '<!ELEMENT' S Name S contentspec S? '>'

  [ VC: Unique Element Type Declaration ]
  No element type may be declared more than once

  </details>

  **C implementation:** [parser.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6672)

  Source: [parser.c:6658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6658) · [parserInternals.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-416) · [LMX adapter: document.lm2:118941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ae2a2568e96dbcb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113674)

  Parse the declaration for a Mixed Element content The leading '(' and spaces have been skipped in #xmlParseElementContentDecl

  **Result:** the list of the xmlElementContent describing the element choices

  **Call shape [`xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L113674):**

  ```lm2
  document\xml\libxml2\xmlParseElementMixedContentDecl(input_ctxt input_inputchk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [51] Mixed ::= '(' S? '#PCDATA' (S? '|' S? Name)* S? ')*' |
  '(' S? '#PCDATA' S? ')'

  [ VC: Proper Group/PE Nesting ] applies to [51] too (see [49])

  [ VC: No Duplicate Types ]
  The same name must not appear more than once in a single
  mixed-content declaration.

  </details>

  **C implementation:** [parser.c:6179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6179)

  Source: [parser.c:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6158) · [parserInternals.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-401) · [LMX adapter: document.lm2:113655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113655)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d94fac5839a88bda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L119242)

  Parse the XML encoding name

  **Result:** the encoding name value or NULL

  **Call shape [`xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L119242):**

  ```lm2
  document\xml\libxml2\xmlParseEncName(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [81] EncName ::= [A-Za-z] ([A-Za-z0-9._] | '-')*

  </details>

  **C implementation:** [parser.c:10020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10020)

  Source: [parser.c:10009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10009) · [parserInternals.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-463) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_89128a469397e2b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L119202)

  Parse the XML encoding declaration

  **Result:** the encoding value or NULL

  **Call shape [`xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L119202):**

  ```lm2
  document\xml\libxml2\xmlParseEncodingDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [80] EncodingDecl ::= S 'encoding' Eq ('"' EncName '"' |
  "'" EncName "'")

  this setups the conversion filters.

  </details>

  **C implementation:** [parser.c:10091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10091)

  Source: [parser.c:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10076) · [parserInternals.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-466) · [LMX adapter: document.lm2:119195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4dd603e72adefd47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L119045)

  Parse an end of tag

  **Call shape [`xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L119045):**

  ```lm2
  document\xml\libxml2\xmlParseEndTag(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [42] ETag ::= '</' Name S? '>'

  With namespace

  [NS 9] ETag ::= '</' QName S? '>'

  </details>

  **C implementation:** [parser.c:8405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-8405)

  Source: [parser.c:8391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-8391) · [parserInternals.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-445) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4713b08e7cd6d1eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L114068)

  Parse an Enumerated attribute type.

  **Result:** XML_ATTRIBUTE_ENUMERATION or XML_ATTRIBUTE_NOTATION

  **Call shape [`xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L114068):**

  ```lm2
  document\xml\libxml2\xmlParseEnumeratedType(input_ctxt input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [57] EnumeratedType ::= NotationType | Enumeration

  [58] NotationType ::= 'NOTATION' S '(' S? Name (S? '|' S? Name)* S? ')'

  </details>

  **C implementation:** [parser.c:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5896)

  Source: [parser.c:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5881) · [parserInternals.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-390) · [LMX adapter: document.lm2:114051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114051)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b618041504fa622e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L119298)

  Parse an Enumeration attribute type.

  **Result:** the enumeration attribute tree built while parsing

  **Call shape [`xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L119298):**

  ```lm2
  document\xml\libxml2\xmlParseEnumerationType(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [59] Enumeration ::= '(' S? Nmtoken (S? '|' S? Nmtoken)* S? ')'

  [ VC: Enumeration ]
  Values of this type must match one of the Nmtoken tokens in
  the declaration

  </details>

  **C implementation:** [parser.c:5823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5823)

  Source: [parser.c:5807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5807) · [parserInternals.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-387) · [LMX adapter: document.lm2:119291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_78126ec950c7b238).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L118963)

  Parse a general parsed entity An external general parsed entity is well-formed if it matches the production labeled extParsedEnt.

  **Result:** 0, -1 in case of error. the parser context is augmented
  as a result of the parsing.

  **Call shape [`xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L118963):**

  ```lm2
  document\xml\libxml2\xmlParseExtParsedEnt(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [78] extParsedEnt ::= TextDecl? content

  </details>

  **C implementation:** [parser.c:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10543)

  Source: [parser.c:10528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10528) · [parser.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1472) · [LMX adapter: document.lm2:118941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7474414f5607ec3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L114046)

  Parse an External ID or a Public ID

  **Result:** the function returns SystemLiteral and in the second
  case publicID receives PubidLiteral, is strict is off
  it is possible to return NULL and have publicID set.

  **Call shape [`xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L114046):**

  ```lm2
  document\xml\libxml2\xmlParseExternalID(input_ctxt input_publicId input_strict)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  NOTE: Productions [75] and [83] interact badly since [75] can generate
  `'PUBLIC' S PubidLiteral S SystemLiteral`

  [75] ExternalID ::= 'SYSTEM' S SystemLiteral
  | 'PUBLIC' S PubidLiteral S SystemLiteral

  [83] PublicID ::= 'PUBLIC' S PubidLiteral

  </details>

  **C implementation:** [parser.c:4792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4792)

  Source: [parser.c:4769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4769) · [parserInternals.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-360) · [LMX adapter: document.lm2:114034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ccd9ecf3ffbdb4a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L113879)

  Parse Markup declarations from an external subset

  **Call shape [`xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L113879):**

  ```lm2
  document\xml\libxml2\xmlParseExternalSubset(input_ctxt input_publicId input_systemId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [30] extSubset ::= textDecl? extSubsetDecl

  [31] extSubsetDecl ::= (markupdecl | conditionalSect |
  PEReference | S) *

  </details>

  **C implementation:** [parser.c:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7064)

  Source: [parser.c:7050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7050) · [parserInternals.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-481) · [LMX adapter: document.lm2:113870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113870)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5abdfa982f86a8b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L112998)

  Parse a well-balanced chunk of an XML document within the context (DTD, namespaces, etc ...) of the given node.

  **Result:** XML_ERR_OK if the chunk is well balanced, and the parser
  error code otherwise

  **Call shape [`xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L112998):**

  ```lm2
  document\xml\libxml2\xmlParseInNodeContext(input_node input_data input_datalen input_options input_lst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allowed sequence for the data is a Well Balanced Chunk defined by
  the content production in the XML grammar:

  [43] content ::= (element | CharData | Reference | CDSect | PI |
  Comment)*

  This function assumes the encoding of `node`'s document which is
  typically not what you want. A better alternative is
  #xmlCtxtParseContent.

  </details>

  **C implementation:** [parser.c:12187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12187)

  Source: [parser.c:12164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12164) · [parser.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1559) · [LMX adapter: document.lm2:112984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39e2cca0473bb1e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L119057)

  Parse markup declarations. Always consumes '<!' or '<?'.

  **Call shape [`xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L119057):**

  ```lm2
  document\xml\libxml2\xmlParseMarkupDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [29] markupdecl ::= elementdecl | AttlistDecl | EntityDecl |
  NotationDecl | PI | Comment

  [ VC: Proper Declaration/PE Nesting ]
  Parameter-entity replacement text must be properly nested with
  markup declarations. That is to say, if either the first character
  or the last character of a markup declaration (markupdecl above) is
  contained in the replacement text for a parameter-entity reference,
  both must be contained in the same replacement text.

  [ WFC: PEs in Internal Subset ]
  In the internal DTD subset, parameter-entity references can occur
  only where markup declarations can occur, not within markup declarations.
  (This does not apply to references that occur in external parameter
  entities or to the external subset.)

  </details>

  **C implementation:** [parser.c:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6943)

  Source: [parser.c:6919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6919) · [parserInternals.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-419) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_98d5d52a9734365d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L119063)

  Parse an XML Misc* optional field.

  **Call shape [`xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L119063):**

  ```lm2
  document\xml\libxml2\xmlParseMisc(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [27] Misc ::= Comment | PI |  S

  </details>

  **C implementation:** [parser.c:10373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10373)

  Source: [parser.c:10363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10363) · [parserInternals.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-478) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df034e26eb42f4c9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L119209)

  Generic production rules.

  **Result:** the Name parsed or NULL

  **Call shape [`xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L119209):**

  ```lm2
  document\xml\libxml2\xmlParseName(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse an XML name.

  deprecated: Internal function, don't use.

  [4] NameChar ::= Letter | Digit | '.' | '-' | '_' | ':' |
  CombiningChar | Extender

  [5] Name ::= (Letter | '_' | ':') (NameChar)*

  [6] Names ::= Name (#x20 Name)*

  </details>

  **C implementation:** [parser.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3187)

  Source: [parser.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3170) · [parserInternals.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-332) · [LMX adapter: document.lm2:119195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa3b781e9da20c74).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L119249)

  Parse an XML Nmtoken.

  **Result:** the Nmtoken parsed or NULL

  **Call shape [`xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L119249):**

  ```lm2
  document\xml\libxml2\xmlParseNmtoken(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [7] Nmtoken ::= (NameChar)+

  [8] Nmtokens ::= Nmtoken (#x20 Nmtoken)*

  </details>

  **C implementation:** [parser.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3417)

  Source: [parser.c:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-3403) · [parserInternals.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-340) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_99a8cea03c7e5938).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L119075)

  Parse a parameter entity reference.

  **Call shape [`xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L119075):**

  ```lm2
  document\xml\libxml2\xmlParsePEReference(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [parser.c:7723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7723)

  Source: [parser.c:7715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7715) · [parserInternals.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-431) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2825f360ba645a5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L119081)

  Parse an XML Processing Instruction.

  **Call shape [`xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L119081):**

  ```lm2
  document\xml\libxml2\xmlParsePI(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [16] PI ::= '<?' PITarget (S (Char* - (Char* '?>' Char*)))? '?>'

  The processing is transferred to SAX once parsed.

  </details>

  **C implementation:** [parser.c:5235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5235)

  Source: [parser.c:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5222) · [parserInternals.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-371) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d7d5b1b0965e04ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L119216)

  Parse the name of a PI

  **Result:** the PITarget name or NULL

  **Call shape [`xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L119216):**

  ```lm2
  document\xml\libxml2\xmlParsePITarget(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [17] PITarget ::= Name - (('X' | 'x') ('M' | 'm') ('L' | 'l'))

  </details>

  **C implementation:** [parser.c:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5121)

  Source: [parser.c:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5109) · [parserInternals.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-368) · [LMX adapter: document.lm2:119195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_02577243029ec963).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L119256)

  Parse an XML public literal

  **Result:** the PubidLiteral parsed or NULL.

  **Call shape [`xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L119256):**

  ```lm2
  document\xml\libxml2\xmlParsePubidLiteral(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [12] PubidLiteral ::= '"' PubidChar* '"' | "'" (PubidChar - "'")* "'"

  </details>

  **C implementation:** [parser.c:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4422)

  Source: [parser.c:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4410) · [parserInternals.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-353) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d87fba215a57bfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L119089)

  Parse and handle entity references in content, depending on the SAX interface, this may end-up in a call to character() if this is a CharRef, a predefined entity, if there is no reference() callback. or if the parser was asked to switch to that mode.

  **Call shape [`xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L119089):**

  ```lm2
  document\xml\libxml2\xmlParseReference(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  Always consumes '&'.

  [67] Reference ::= EntityRef | CharRef

  </details>

  **C implementation:** [parser.c:7133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7133)

  Source: [parser.c:7119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-7119) · [parserInternals.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-428) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0239f065fada6152).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L118972)

  Parse the XML standalone declaration

  **Result:** 1 if standalone="yes"
  0 if standalone="no"
  -2 if standalone attribute is missing or invalid
  (A standalone value of -2 means that the XML declaration was found,
  but no value was specified for the standalone attribute).

  **Call shape [`xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L118972):**

  ```lm2
  document\xml\libxml2\xmlParseSDDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [32] SDDecl ::= S 'standalone' Eq
  (("'" ('yes' | 'no') "'") | ('"' ('yes' | 'no')'"'))

  [ VC: Standalone Document Declaration ]
  TODO The standalone document declaration must have the value "no"
  if any external markup declarations contain declarations of:
  - attributes with default values, if elements to which these
  attributes apply appear in the document without specifications
  of values for these attributes, or
  - entities (other than amp, lt, gt, apos, quot), if references
  to those entities appear in the document, or
  - attributes with values subject to normalization, where the
  attribute appears in the document with a value which will change
  as a result of normalization, or
  - element types with element content, if white space occurs directly
  within any instance of those types.

  </details>

  **C implementation:** [parser.c:10168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10168)

  Source: [parser.c:10136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10136) · [parserInternals.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-469) · [LMX adapter: document.lm2:118941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2db342054f4fbacf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L119223)

  Parse a start tag. Always consumes '<'.

  **Result:** the element name parsed

  **Call shape [`xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L119223):**

  ```lm2
  document\xml\libxml2\xmlParseStartTag(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [40] STag ::= '<' Name (S Attribute)* S? '>'

  [ WFC: Unique Att Spec ]
  No attribute name may appear more than once in the same start-tag or
  empty-element tag.

  [44] EmptyElemTag ::= '<' Name (S Attribute)* S? '/>'

  [ WFC: Unique Att Spec ]
  No attribute name may appear more than once in the same start-tag or
  empty-element tag.

  With namespace:

  [NS 8] STag ::= '<' QName (S Attribute)* S? '>'

  [NS 10] EmptyElement ::= '<' QName (S Attribute)* S? '/>'

  </details>

  **C implementation:** [parser.c:8214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-8214)

  Source: [parser.c:8186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-8186) · [parserInternals.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-442) · [LMX adapter: document.lm2:119195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c44e30a3c7322a88).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L119263)

  Parse an XML Literal

  **Result:** the SystemLiteral parsed or NULL

  **Call shape [`xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L119263):**

  ```lm2
  document\xml\libxml2\xmlParseSystemLiteral(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [11] SystemLiteral ::= ('"' [^"]* '"') | ("'" [^']* "'")

  </details>

  **C implementation:** [parser.c:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4350)

  Source: [parser.c:4338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-4338) · [parserInternals.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-350) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76f7f38a71eb7349).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L119095)

  Parse an XML declaration header for external entities

  **Call shape [`xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L119095):**

  ```lm2
  document\xml\libxml2\xmlParseTextDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [77] TextDecl ::= '<?xml' VersionInfo? EncodingDecl S? '?>'

  </details>

  **C implementation:** [parser.c:6990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6990)

  Source: [parser.c:6980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-6980) · [parserInternals.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-475) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_529a9e6de7e49d0f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L108093)

  Parse an URI based on RFC 3986

  **Result:** a newly built xmlURI or NULL in case of error

  **Call shape [`xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L108093):**

  ```lm2
  document\xml\libxml2\xmlParseURI(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  URI-reference = [ absoluteURI | relativeURI ] [ "\#" fragment ]

  </details>

  **C implementation:** [uri.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-995)

  Source: [uri.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-986) · [uri.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-69) · [LMX adapter: document.lm2:108086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108086)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc7c0a78eb767e32).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L108584)

  Parse an URI but allows to keep intact the original fragments.

  **Result:** a newly built xmlURI or NULL in case of error

  **Call shape [`xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L108584):**

  ```lm2
  document\xml\libxml2\xmlParseURIRaw(input_str input_raw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  URI-reference = URI / relative-ref

  </details>

  **C implementation:** [uri.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1026)

  Source: [uri.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1016) · [uri.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-74) · [LMX adapter: document.lm2:108575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_53a5a65b2479f27b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L116073)

  Parse an URI reference string based on RFC 3986 and fills in the appropriate fields of the `uri` structure

  **Result:** 0 or the error code

  **Call shape [`xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L116073):**

  ```lm2
  document\xml\libxml2\xmlParseURIReference(input_uri input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  URI-reference = URI / relative-ref

  </details>

  **C implementation:** [uri.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1012)

  Source: [uri.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1001) · [uri.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-77) · [LMX adapter: document.lm2:116064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116064)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3aa055129c004ca6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L108754)

  Parse an URI based on RFC 3986

  **Result:** 0 on success, an error code (typically 1) if the URI is invalid
  or -1 if a memory allocation failed.

  **Call shape [`xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L108754):**

  ```lm2
  document\xml\libxml2\xmlParseURISafe(input_str input_uri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  URI-reference = [ absoluteURI | relativeURI ] [ "\#" fragment ]

  since: 2.13.0

  </details>

  **C implementation:** [uri.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-962)

  Source: [uri.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-949) · [uri.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-71) · [LMX adapter: document.lm2:108745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108745)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_65aa8b3144281e62).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L119270)

  Parse the XML version.

  **Result:** the version string, e.g. "1.0"

  **Call shape [`xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L119270):**

  ```lm2
  document\xml\libxml2\xmlParseVersionInfo(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [24] VersionInfo ::= S 'version' Eq (' VersionNum ' | " VersionNum ")

  [25] Eq ::= S? '=' S?

  </details>

  **C implementation:** [parser.c:9976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9976)

  Source: [parser.c:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9962) · [parserInternals.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-460) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2cf8e15e7ded02b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L119277)

  Parse the XML version value.

  **Result:** the string giving the XML version number, or NULL

  **Call shape [`xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L119277):**

  ```lm2
  document\xml\libxml2\xmlParseVersionNum(input_ctxt)
  ```

  <a id="worked-capi_88f00d0f2121579f"></a>
  **LMX example · `xmlParseVersionNum`**

  Save the address returned by `xmlParseVersionNum` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\XML_DEPRECATED_xmlChar: address := document\xml\libxml2\xmlParseVersionNum(ctxt)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [26] VersionNum ::= '1.' [0-9]+

  In practice allow [0-9].[0-9]+ at that level

  </details>

  **C implementation:** [parser.c:9905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9905)

  Source: [parser.c:9892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-9892) · [parserInternals.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-457) · [LMX adapter: document.lm2:119227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_88f00d0f2121579f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L119101)

  Parse an XML declaration header

  **Call shape [`xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L119101):**

  ```lm2
  document\xml\libxml2\xmlParseXMLDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [23] XMLDecl ::= '<?xml' VersionInfo EncodingDecl? SDDecl? S? '?>'

  </details>

  **C implementation:** [parser.c:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10230)

  Source: [parser.c:10220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-10220) · [parserInternals.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-472) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e464c6d035d88b68).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114285)

  Insert node info record into the sorted sequence

  **Call shape [`xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114285):**

  ```lm2
  document\xml\libxml2\xmlParserAddNodeInfo(input_ctxt input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3616)

  Source: [parserInternals.c:3607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3607) · [parser.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1667) · [LMX adapter: document.lm2:114277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2952b3bd1a9e6eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac47c1e73e01d28e)

  Legacy error handlers.

  **Call form `xmlParserError`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-841)

  Source: [xmlerror.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1016) · [LMX description: scientific_formats_libxml2.lmx:978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-978) · [xmlerror.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1020) · [LMX description: scientific_formats_libxml2.lmx:978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac47c1e73e01d28e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114152)

  Node infos.

  **Result:** an xmlParserNodeInfo block pointer or NULL

  **Call shape [`xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L114152):**

  ```lm2
  document\xml\libxml2\xmlParserFindNodeInfo(input_ctxt input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the parser node info struct for a given node

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:3515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3515)

  Source: [parserInternals.c:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3505) · [parser.h:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1648) · [LMX adapter: document.lm2:114143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_00c4de00582d642c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L114489)

  Find the index that the info record for the given node is or should be at in a sorted sequence.

  **Result:** a long indicating the position of the record

  **Call shape [`xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L114489):**

  ```lm2
  document\xml\libxml2\xmlParserFindNodeInfoIndex(input_seq input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3576)

  Source: [parserInternals.c:3565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3565) · [parser.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1663) · [LMX adapter: document.lm2:114480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e2b46f1ad5c948c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L107992)

  lookup the directory for that file

  **Result:** a new allocated string containing the directory, or NULL.

  **Call shape [`xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L107992):**

  ```lm2
  document\xml\libxml2\xmlParserGetDirectory(input_filename)
  ```

  **C implementation:** [xmlIO.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2712)

  Source: [xmlIO.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2705) · [xmlIO.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-237) · [LMX adapter: document.lm2:107985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107985)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7cf98ca3553ff1ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L119107)

  [69] PEReference ::= '%' Name ';'

  **Call shape [`xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L119107):**

  ```lm2
  document\xml\libxml2\xmlParserHandlePEReference(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, do not use.

  [ WFC: No Recursion ]
  A parsed entity must not contain a recursive
  reference to itself, either directly or indirectly.

  [ WFC: Entity Declared ]
  In a document without any DTD, a document with only an internal DTD
  subset which contains no parameter entity references, or a document
  with "standalone='yes'", ...  ... The declaration of a parameter
  entity must precede any reference to it...

  [ VC: Entity Declared ]
  In a document with an external subset or external parameter entities
  with "standalone='no'", ...  ... The declaration of a parameter entity
  must precede any reference to it...

  [ WFC: In DTD ]
  Parameter-entity references may only appear in the DTD.
  NOTE: misleading but this is handled.

  A PEReference may have been detected in the current input stream
  the handling is done accordingly to
  http://www.w3.org/TR/REC-xml#entproc
  i.e.
  - Included in literal in entity values
  - Included as Parameter Entity reference within DTDs

  </details>

  **C implementation:** [parser.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2779)

  Source: [parser.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2746) · [parserInternals.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-519) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1ff42efb51dbfc52).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L118006)

  Displays current context within the input content for error reporting.

  **Call shape [`xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L118006):**

  ```lm2
  document\xml\libxml2\xmlParserPrintFileContext(input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlFormatError.

  </details>

  **C implementation:** [error.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-396)

  Source: [error.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-387) · [xmlerror.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1039) · [LMX adapter: document.lm2:118001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_551a7e16045e4909).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L118012)

  Displays the associated file and line information for the current input.

  **Call shape [`xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L118012):**

  ```lm2
  document\xml\libxml2\xmlParserPrintFileInfo(input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlFormatError.

  </details>

  **C implementation:** [error.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-339)

  Source: [error.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-329) · [xmlerror.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1037) · [LMX adapter: document.lm2:118001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_509b64add39e734a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_761414720c44c260)

  **Call form `xmlParserWarning`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-865)

  Source: [xmlerror.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1024) · [LMX description: scientific_formats_libxml2.lmx:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1002)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_761414720c44c260).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L119117)

  **Result:** the current xmlChar in the parser context

  **Call shape [`xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L119117):**

  ```lm2
  document\xml\libxml2\xmlPopInput(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [parser.c:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2517)

  Source: [parser.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2510) · [parserInternals.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-315) · [LMX adapter: document.lm2:119111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_74de7ac24dc91bc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L114166)

  Push an input stream onto the stack.

  **Result:** -1 in case of error or the index in the input stack

  **Call shape [`xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L114166):**

  ```lm2
  document\xml\libxml2\xmlPushInput(input_ctxt input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [parser.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2538)

  Source: [parser.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2528) · [parserInternals.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-311) · [LMX adapter: document.lm2:114157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114157)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_24a3a0894360b599).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L118979)

  other commodities shared between parser.c and parserInternals.

  **Result:** the number of space chars skipped

  **Call shape [`xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L118979):**

  ```lm2
  document\xml\libxml2\xmlSkipBlankChars(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Skip whitespace in the input stream.

  deprecated: Internal function, do not use.

  </details>

  **C implementation:** [parser.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2355)

  Source: [parser.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2346) · [parserInternals.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-509) · [LMX adapter: document.lm2:118941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4422bd515303a3cd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L113912)

  **Call shape [`xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L113912):**

  ```lm2
  document\xml\libxml2\xmlStringCurrentChar(input_ctxt input_cur input_len)
  ```

  **C implementation:** [parserInternals.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1062)

  Source: [parserInternals.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-515) · [LMX adapter: document.lm2:113902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113902)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a0b98516e33ee23).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Encodings, input buffers and options

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `handler` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | An input buffer, encoding converter and parser settings. Flags/feature selects a capability, while limit sets the corresponding processing bound. |

- [`document\xml\xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L118993)

  This function provides the current index of the parser relative to the start of the current entity. This function is computed in bytes from the beginning starting at zero and finishing at the size in byte of the file if parsing a file. The function is of constant cost if the input is UTF-8 but can be costly if run on non-UTF-8 input.

  **Result:** the index in bytes from the beginning of the entity or -1
  in case the index could not be computed.

  **Call shape [`xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L118993):**

  ```lm2
  document\xml\libxml2\xmlByteConsumed(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [encoding.c:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2223)

  Source: [encoding.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2208) · [parser.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1685) · [LMX adapter: document.lm2:118983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118983)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5124a013d336b311).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L117521)

  Checks that the value conforms to the LanguageID production:

  **Result:** 1 if correct 0 otherwise

  **Call shape [`xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L117521):**

  ```lm2
  document\xml\libxml2\xmlCheckLanguageID(input_lang)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, do not use.

  NOTE: this is somewhat deprecated, those productions were removed from
  the XML Second edition.

  [33] LanguageID ::= Langcode ('-' Subcode)*
  [34] Langcode ::= ISO639Code |  IanaCode |  UserCode
  [35] ISO639Code ::= ([a-z] | [A-Z]) ([a-z] | [A-Z])
  [36] IanaCode ::= ('i' | 'I') '-' ([a-z] | [A-Z])+
  [37] UserCode ::= ('x' | 'X') '-' ([a-z] | [A-Z])+
  [38] Subcode ::= ([a-z] | [A-Z])+

  The current REC reference the successors of RFC 1766, currently 5646

  http://www.rfc-editor.org/rfc/rfc5646.txt

  langtag       = language
  ["-" script]
  ["-" region]
  *("-" variant)
  *("-" extension)
  ["-" privateuse]
  language      = 2*3ALPHA            ; shortest ISO 639 code
  ["-" extlang]       ; sometimes followed by
  ; extended language subtags
  / 4ALPHA              ; or reserved for future use
  / 5*8ALPHA            ; or registered language subtag

  extlang       = 3ALPHA              ; selected ISO 639 codes
  *2("-" 3ALPHA)      ; permanently reserved

  script        = 4ALPHA              ; ISO 15924 code

  region        = 2ALPHA              ; ISO 3166-1 code
  / 3DIGIT              ; UN M.49 code

  variant       = 5*8alphanum         ; registered variants
  / (DIGIT 3alphanum)

  extension     = singleton 1*("-" (2*8alphanum))

  ; Single alphanumerics
  ; "x" reserved for private use
  singleton     = DIGIT               ; 0 - 9
  / %x41-57             ; A - W
  / %x59-5A             ; Y - Z
  / %x61-77             ; a - w
  / %x79-7A             ; y - z

  it sounds right to still allow Irregular i-xxx IANA and user codes too
  The parser below doesn't try to cope with extension or privateuse
  that could be added but that's not interoperable anyway

  </details>

  **C implementation:** [parser.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-1303)

  Source: [parser.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-1243) · [parserInternals.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-521) · [LMX adapter: document.lm2:117514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9078109d94fd1820).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L116900)

  Check whether thread-local storage could be allocated.

  **Result:** 0 on success or -1 if a memory allocation failed. A failed
  allocation signals a typically fatal and irrecoverable out-of-memory
  situation. Don't call any library functions in this case.

  **Call shape [`xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L116900):**

  ```lm2
  document\xml\libxml2\xmlCheckThreadLocalStorage()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In cross-platform code running in multithreaded environments, this
  function should be called once in each thread before calling other
  library functions to make sure that thread-local storage was
  allocated properly.

  since: 2.12.0

  </details>

  **C implementation:** [globals.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-773)

  Source: [globals.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-759) · [threads.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-32) · [LMX adapter: document.lm2:116892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116892)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdeb5dc85cc14de9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L116809)

  **Call shape [`xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L116809):**

  ```lm2
  document\xml\libxml2\xmlCleanupGlobals()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is a no-op. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have call cleanup functions at all.

  </details>

  **C implementation:** [globals.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-378)

  Source: [globals.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-372) · [parser.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1388) · [LMX adapter: document.lm2:116791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2821737dc28b3c8a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L117075)

  Free global memory allocations.

  **Call shape [`xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L117075):**

  ```lm2
  document\xml\libxml2\xmlCleanupParser()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is named somewhat misleadingly. It does not clean up
  parser state but frees global memory allocated by various components
  of the library.

  Since 2.9.11, cleanup is performed automatically on most platforms
  and there's no need at all for manual cleanup. This includes all
  compilers and platforms that support GCC-style destructor attributes
  as well as Windows DLLs.

  This function should only be used to avoid false positives from
  memory leak checkers if automatic cleanup isn't possible, for
  example with static builds on MSVC.

  WARNING: xmlCleanupParser is not thread-safe. If this function is
  called and any threads that could make calls into libxml2 are
  still running, memory corruption is likely to occur.

  No library calls must be made (from any thread) after calling this
  function. In general, *this function should only be called right
  before the whole process exits.* Calling this function too early
  will lead to memory corruption.

  </details>

  **C implementation:** [threads.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-443)

  Source: [threads.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-417) · [parser.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1382) · [LMX adapter: document.lm2:117052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5dae972afa3af06b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L116820)

  **Call shape [`xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L116820):**

  ```lm2
  document\xml\libxml2\xmlCleanupThreads()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is a no-op. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have call cleanup functions at all.

  </details>

  **C implementation:** [threads.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-325)

  Source: [threads.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-318) · [threads.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-64) · [LMX adapter: document.lm2:116791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc1b3059b331af7f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119478)

  Clear (release memory and reinitialize) node info sequence

  **Call shape [`xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L119478):**

  ```lm2
  document\xml\libxml2\xmlClearNodeInfoSeq(input_seq)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parserInternals.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3556)

  Source: [parserInternals.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3548) · [parser.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1660) · [LMX adapter: document.lm2:119472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9dbc16cd9df1dd90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L109050)

  **Call shape [`xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L109050):**

  ```lm2
  document\xml\libxml2\xmlCopyChar(input_len input_out input_val)
  ```

  **C implementation:** [parserInternals.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1129)

  Source: [parserInternals.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-533) · [LMX adapter: document.lm2:109041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109041)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb38d2c96f982aee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L111295)

  append the char value in the array

  **Result:** the number of xmlChar written

  **Call shape [`xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L111295):**

  ```lm2
  document\xml\libxml2\xmlCopyCharMultiByte(input_out input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [parserInternals.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1086)

  Source: [parserInternals.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1076) · [parserInternals.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-530) · [LMX adapter: document.lm2:111286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_685c16ae92e5f2e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L118245)

  Frees the DOM-wrapper context.

  **Call shape [`xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L118245):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapFreeCtxt(input_ctxt)
  ```

  **C implementation:** [tree.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6950)

  Source: [tree.c:6944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6944) · [tree.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1435) · [LMX adapter: document.lm2:118240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118240)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fc08511190d7549c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L116988)

  DOM-wrapper helper functions.

  **Result:** the xmlDOMWrapCtxt or NULL in case of an internal error.

  **Call shape [`xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L116988):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapNewCtxt()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocates and initializes a new DOM-wrapper context.

  </details>

  **C implementation:** [tree.c:6933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6933)

  Source: [tree.c:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6927) · [tree.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1429) · [LMX adapter: document.lm2:116981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116981)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_15b14901d93f568f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L109768)

  **Call shape [`xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L109768):**

  ```lm2
  document\xml\libxml2\xmlDllMain(input_hinstDLL input_fdwReason input_lpvReserved)
  ```

  Source: [threads.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-70) · [LMX adapter: document.lm2:109759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d610fbd39738b99e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L119457)

  Free up an input stream.

  **Call shape [`xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L119457):**

  ```lm2
  document\xml\libxml2\xmlFreeInputStream(input_input)
  ```

  **C implementation:** [parserInternals.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1768)

  Source: [parserInternals.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1762) · [parserInternals.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-317) · [LMX adapter: document.lm2:119452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119452)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ba50164d1a5d0705).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L118652)

  Free a mutex.

  **Call shape [`xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L118652):**

  ```lm2
  document\xml\libxml2\xmlFreeMutex(input_tok)
  ```

  **C implementation:** [threads.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-108)

  Source: [threads.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-102) · [threads.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-41) · [LMX adapter: document.lm2:118647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_896f6b2835214e7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L119553)

  Used to reclaim resources associated with a reentrant mutex.

  **Call shape [`xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L119553):**

  ```lm2
  document\xml\libxml2\xmlFreeRMutex(input_tok)
  ```

  **C implementation:** [threads.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-219)

  Source: [threads.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-212) · [threads.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-50) · [LMX adapter: document.lm2:119548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26549aeba6394ce6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L120986)

  Examines if the library has been compiled with a given feature.

  **Result:** zero (0) if the feature does not exist or an unknown
  feature is requested, non-zero otherwise.

  **Call shape [`xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L120986):**

  ```lm2
  document\xml\libxml2\xmlHasFeature(input_feature)
  ```

  <a id="worked-capi_526e0055397c2431"></a>
  **LMX example · `xmlHasFeature`**

  Compare the result of `xmlHasFeature` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\xml\libxml2\xmlHasFeature(feature)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [parser.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-495)

  Source: [parser.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-487) · [parser.h:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2156) · [LMX adapter: document.lm2:120979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120979)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_526e0055397c2431).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114475)

  Use encoding handler to decode input data.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114475):**

  ```lm2
  document\xml\libxml2\xmlInputSetEncodingHandler(input_input input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Closes the handler on error.

  </details>

  **C implementation:** [parserInternals.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1352)

  Source: [parserInternals.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1342) · [parser.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2071) · [LMX adapter: document.lm2:114466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114466)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_41a104c4b967de4a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L108131)

  Check whether the character is allowed by the production

  **Result:** 0 if not, non-zero otherwise

  **Call shape [`xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L108131):**

  ```lm2
  document\xml\libxml2\xmlIsLetter(input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  ```
  [84] Letter ::= BaseChar | Ideographic
  ```

  </details>

  **C implementation:** [parserInternals.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-584)

  Source: [parserInternals.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-571) · [parserInternals.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-256) · [LMX adapter: document.lm2:108124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108124)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0dc151dc35bd3404).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L108250)

  Set and return the previous value for default blanks text nodes support.

  **Result:** the last value for 0 for no substitution, 1 for substitution.

  **Call shape [`xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L108250):**

  ```lm2
  document\xml\libxml2\xmlKeepBlanksDefault(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use the modern options API with XML_PARSE_NOBLANKS.

  </details>

  **C implementation:** [parserInternals.c:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3731)

  Source: [parserInternals.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3721) · [parser.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1417) · [LMX adapter: document.lm2:108243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108243)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1f0b12d39cc8555e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L108259)

  **Call shape [`xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L108259):**

  ```lm2
  document\xml\libxml2\xmlLineNumbersDefault(input_val)
  ```

  **C implementation:** [parserInternals.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3700)

  Source: [parser.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1425) · [LMX adapter: document.lm2:108254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108254)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e4e559cb414fb609).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117093)

  #xmlLockLibrary is used to take out a re-entrant lock on the libxml2 library.

  **Call shape [`xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117093):**

  ```lm2
  document\xml\libxml2\xmlLockLibrary()
  ```

  **C implementation:** [threads.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-294)

  Source: [threads.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-289) · [threads.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-59) · [LMX adapter: document.lm2:117052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_423cc3f828f6f46f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L118658)

  #xmlMutexLock is used to lock a libxml2 token.

  **Call shape [`xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L118658):**

  ```lm2
  document\xml\libxml2\xmlMutexLock(input_tok)
  ```

  **C implementation:** [threads.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-123)

  Source: [threads.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-117) · [threads.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-37) · [LMX adapter: document.lm2:118647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44c9f078d73c74f5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L118664)

  #xmlMutexUnlock is used to unlock a libxml2 token.

  **Call shape [`xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L118664):**

  ```lm2
  document\xml\libxml2\xmlMutexUnlock(input_tok)
  ```

  **C implementation:** [threads.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-145)

  Source: [threads.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-139) · [threads.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-39) · [LMX adapter: document.lm2:118647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118647)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ffd88a243a1e107b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L114221)

  Create a new input stream structure encapsulating the `input` into a stream suitable for the parser.

  **Result:** the new input stream or NULL

  **Call shape [`xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L114221):**

  ```lm2
  document\xml\libxml2\xmlNewIOInputStream(input_ctxt input_input input_enc)
  ```

  **C implementation:** [parserInternals.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2193)

  Source: [parserInternals.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2183) · [parser.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1644) · [LMX adapter: document.lm2:114210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fe969ac4644c1b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L108710)

  Creates a new parser input to read from a file descriptor.

  **Result:** a new parser input or NULL if a memory allocation failed.

  **Call shape [`xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L108710):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromFd(input_url input_fd input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `url` is used as base to resolve external entities and for
  error reporting.

  `fd` is closed after parsing has finished.

  Supported `flags` are XML_INPUT_UNZIP to decompress data
  automatically. This feature is deprecated and will be removed
  in a future release.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2016)

  Source: [parserInternals.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1996) · [parser.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2065) · [LMX adapter: document.lm2:108699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108699)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52b9a3e59feae6fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L113552)

  Create a new input stream based on a file or an URL.

  **Result:** the new input stream or NULL in case of error

  **Call shape [`xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L113552):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromFile(input_ctxt input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike the default external entity loader, this function
  doesn't use XML catalogs.

  deprecated: Use #xmlNewInputFromUrl.

  </details>

  **C implementation:** [parserInternals.c:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2505)

  Source: [parserInternals.c:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2492) · [parserInternals.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-319) · [LMX adapter: document.lm2:113543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21aae1c35d76d07a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L108925)

  **Call shape [`xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L108925):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromIO(input_url input_ioRead input_ioClose input_ioCtxt input_flags)
  ```

  **C implementation:** [parserInternals.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2091)

  Source: [parser.h:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2067) · [LMX adapter: document.lm2:108912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3f0b56fbcb92f06e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L108478)

  Creates a new parser input to read from a memory area.

  **Result:** a new parser input or NULL if a memory allocation failed.

  **Call shape [`xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L108478):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromMemory(input_url input_mem input_size input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `url` is used as base to resolve external entities and for
  error reporting.

  If the XML_INPUT_BUF_STATIC flag is set, the memory area must
  stay unchanged until parsing has finished. This can avoid
  temporary copies.

  If the XML_INPUT_BUF_ZERO_TERMINATED flag is set, the memory
  area must contain a zero byte after the buffer at position `size`.
  This can avoid temporary copies.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1891)

  Source: [parserInternals.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1868) · [parser.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2059) · [LMX adapter: document.lm2:108465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108465)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25694607fddf3ebe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L108460)

  Creates a new parser input to read from a zero-terminated string.

  **Result:** a new parser input or NULL if a memory allocation failed.

  **Call shape [`xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L108460):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromString(input_url input_str input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `url` is used as base to resolve external entities and for
  error reporting.

  If the XML_INPUT_BUF_STATIC flag is set, the string must
  stay unchanged until parsing has finished. This can avoid
  temporary copies.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1953)

  Source: [parserInternals.c:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1935) · [parser.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2062) · [LMX adapter: document.lm2:108450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108450)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2935db306355da34).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L108941)

  New input API

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L108941):**

  ```lm2
  document\xml\libxml2\xmlNewInputFromUrl(input_url input_flags input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new input stream based on a file or a URL.

  The flag XML_INPUT_UNZIP allows decompression.

  The flag XML_INPUT_NETWORK allows network access.

  The following resource loaders will be called if they were
  registered (in order of precedence):

  - the per-thread #xmlParserInputBufferCreateFilenameFunc set with
  #xmlParserInputBufferCreateFilenameDefault (deprecated)
  - the default loader which will return
  - the result from a matching global input callback set with
  #xmlRegisterInputCallbacks (deprecated)
  - a file opened from the filesystem, with automatic detection
  of compressed files if support is compiled in.

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2446)

  Source: [parserInternals.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2420) · [parser.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-2051) · [LMX adapter: document.lm2:108930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108930)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f05b17feba362f1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L119371)

  Create a new input stream structure.

  **Result:** the new input stream or NULL

  **Call shape [`xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L119371):**

  ```lm2
  document\xml\libxml2\xmlNewInputStream(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlNewInputFromUrl or similar functions.

  </details>

  **C implementation:** [parserInternals.c:1789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1789)

  Source: [parserInternals.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1780) · [parserInternals.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-322) · [LMX adapter: document.lm2:119357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119357)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e92b5e6dc0cced36).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L117008)

  #xmlNewMutex is used to allocate a libxml2 token struct for use in synchronizing access to data.

  **Result:** a new simple mutex pointer or NULL in case of error

  **Call shape [`xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L117008):**

  ```lm2
  document\xml\libxml2\xmlNewMutex()
  ```

  **C implementation:** [threads.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-74)

  Source: [threads.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-67) · [threads.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-35) · [LMX adapter: document.lm2:117001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bfc634087b6dd4c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L117029)

  Used to allocate a reentrant mutex for use in synchronizing access to data. token_r is a re-entrant lock and thus useful for synchronizing access to data structures that may be manipulated in a recursive fashion.

  **Result:** the new reentrant mutex pointer or NULL in case of error

  **Call shape [`xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L117029):**

  ```lm2
  document\xml\libxml2\xmlNewRMutex()
  ```

  **C implementation:** [threads.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-184)

  Source: [threads.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-175) · [threads.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-44) · [LMX adapter: document.lm2:117021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117021)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_95f615d08066fd90).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L113791)

  Input Streams.

  **Result:** the new input stream

  **Call shape [`xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L113791):**

  ```lm2
  document\xml\libxml2\xmlNewStringInputStream(input_ctxt input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new input stream based on a memory buffer.

  deprecated: Use #xmlNewInputFromString.

  </details>

  **C implementation:** [parserInternals.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2265)

  Source: [parserInternals.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2255) · [parserInternals.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-294) · [LMX adapter: document.lm2:113782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d09217854fd86464).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L108266)

  Set and return the previous value for enabling pedantic warnings.

  **Result:** the last value for 0 for no substitution, 1 for substitution.

  **Call shape [`xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L108266):**

  ```lm2
  document\xml\libxml2\xmlPedanticParserDefault(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use the modern options API with XML_PARSE_PEDANTIC.

  </details>

  **C implementation:** [parserInternals.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3683)

  Source: [parserInternals.c:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3673) · [parser.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1422) · [LMX adapter: document.lm2:108254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108254)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9cf527b7bee86fd6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L119559)

  #xmlRMutexLock is used to lock a libxml2 token_r.

  **Call shape [`xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L119559):**

  ```lm2
  document\xml\libxml2\xmlRMutexLock(input_tok)
  ```

  **C implementation:** [threads.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-233)

  Source: [threads.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-227) · [threads.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-46) · [LMX adapter: document.lm2:119548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef2b5f08ed853ab0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L119564)

  **Call shape [`xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L119564):**

  ```lm2
  document\xml\libxml2\xmlRMutexUnlock(input_tok)
  ```

  **C implementation:** [threads.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-265)

  Source: [threads.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-48) · [LMX adapter: document.lm2:119548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e2146339002990b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L117477)

  Recovery mode

  **Result:** the resulting document tree or NULL in case of failure

  **Call shape [`xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L117477):**

  ```lm2
  document\xml\libxml2\xmlRecoverDoc(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse an XML in-memory document and build a tree.
  In the case the document is not Well Formed, a attempt to build a
  tree is tried anyway

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT | XML_PARSE_RECOVER.

  deprecated: Use #xmlReadDoc with XML_PARSE_RECOVER.

  </details>

  **C implementation:** [parser.c:12596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12596)

  Source: [parser.c:12581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12581) · [parser.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1450) · [LMX adapter: document.lm2:117470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_632eac82877d0a2a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L107981)

  Parse an XML file and build a tree. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time. In the case the document is not Well Formed, it attempts to build a tree anyway

  **Result:** the resulting document tree or NULL in case of failure

  **Call shape [`xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L107981):**

  ```lm2
  document\xml\libxml2\xmlRecoverFile(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT | XML_PARSE_RECOVER.

  deprecated: Use #xmlReadFile with XML_PARSE_RECOVER.

  </details>

  **C implementation:** [parser.c:12635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12635)

  Source: [parser.c:12619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12619) · [parser.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1462) · [LMX adapter: document.lm2:107958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107958)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_00f00a466db71651).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L108493)

  Parse an XML in-memory block and build a tree. In the case the document is not Well Formed, an attempt to build a tree is tried anyway

  **Result:** the resulting document tree or NULL in case of error

  **Call shape [`xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L108493):**

  ```lm2
  document\xml\libxml2\xmlRecoverMemory(input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses deprecated global variables to set parser options
  which default to XML_PARSE_NODICT | XML_PARSE_RECOVER.

  deprecated: Use #xmlReadMemory with XML_PARSE_RECOVER.

  </details>

  **C implementation:** [parser.c:12872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12872)

  Source: [parser.c:12857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12857) · [parser.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1458) · [LMX adapter: document.lm2:108483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4b162ca49abbb20e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L114627)

  Semi private function used to pass information to a parser context which are a combination of xmlRelaxNGParserFlag .

  **Result:** 0 if success and -1 in case of error

  **Call shape [`xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L114627):**

  ```lm2
  document\xml\libxml2\xmlRelaxParserSetFlag(input_ctxt input_flag)
  ```

  **C implementation:** [relaxng.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-1328)

  Source: [relaxng.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-1319) · [relaxng.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-136) · [LMX adapter: document.lm2:114617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114617)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_67f025d4bf08c1c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L114641)

  Semi private function used to set the include recursion limit to a parser context. Set to 0 to use the default value.

  **Result:** 0 if success and -1 in case of error

  **Call shape [`xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L114641):**

  ```lm2
  document\xml\libxml2\xmlRelaxParserSetIncLImit(input_ctxt input_limit)
  ```

  **C implementation:** [relaxng.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-1352)

  Source: [relaxng.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Frelaxng.c&lang=en#line-1343) · [relaxng.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Frelaxng.h&lang=en#line-140) · [LMX adapter: document.lm2:114631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114631)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33ef8fdb03454863).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L113807)

  Setup the parser context to parse a new buffer; Clears any prior contents from the parser context. The buffer parameter must not be NULL, but the filename parameter can be

  **Call shape [`xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L113807):**

  ```lm2
  document\xml\libxml2\xmlSetupParserForBuffer(input_ctxt input_buffer input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [parser.c:12652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12652)

  Source: [parser.c:12640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-12640) · [parser.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1607) · [LMX adapter: document.lm2:113796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113796)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4898bab4ef050ac4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L113928)

  Namespaces.

  **Result:** the local part, and prefix is updated
  to get the Prefix if any.

  **Call shape [`xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L113928):**

  ```lm2
  document\xml\libxml2\xmlSplitQName(input_ctxt input_name input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse an UTF8 encoded XML qualified name string

  deprecated: Don't use.

  </details>

  **C implementation:** [parser.c:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2940)

  Source: [parser.c:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-2927) · [parserInternals.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-324) · [LMX adapter: document.lm2:113917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113917)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8cf0e59fb9025e1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L119425)

  Blocks further parser processing

  **Call shape [`xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L119425):**

  ```lm2
  document\xml\libxml2\xmlStopParser(input_ctxt)
  ```

  **C implementation:** [parser.c:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11428)

  Source: [parser.c:11422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11422) · [parser.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1419) · [LMX adapter: document.lm2:119395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119395)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e8c5be95fbc6b98).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L114326)

  Use encoding specified by enum to decode input data. This overrides the encoding found in the XML declaration.

  **Result:** 0 in case of success, -1 otherwise

  **Call shape [`xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L114326):**

  ```lm2
  document\xml\libxml2\xmlSwitchEncoding(input_ctxt input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can also be used to override the encoding of chunks
  passed to #xmlParseChunk.

  </details>

  **C implementation:** [parserInternals.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1262)

  Source: [parserInternals.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1250) · [parserInternals.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-280) · [LMX adapter: document.lm2:114317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114317)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1bf4fbe0fabbcf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L113539)

  Use specified encoding to decode input data. This overrides the encoding found in the XML declaration.

  **Result:** 0 in case of success, -1 otherwise

  **Call shape [`xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L113539):**

  ```lm2
  document\xml\libxml2\xmlSwitchEncodingName(input_ctxt input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can also be used to override the encoding of chunks
  passed to #xmlParseChunk.

  since: 2.13.0

  </details>

  **C implementation:** [parserInternals.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1335)

  Source: [parserInternals.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1321) · [parserInternals.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-283) · [LMX adapter: document.lm2:113530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a113b931bab5b3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L114254)

  Use encoding handler to decode input data.

  **Result:** 0 in case of success, -1 otherwise

  **Call shape [`xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L114254):**

  ```lm2
  document\xml\libxml2\xmlSwitchInputEncoding(input_ctxt input_input input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [parserInternals.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1451)

  Source: [parserInternals.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1440) · [parserInternals.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-290) · [LMX adapter: document.lm2:114243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114243)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_27b3b1a426557c90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L114082)

  Use encoding handler to decode input data.

  **Result:** 0 in case of success, -1 otherwise

  **Call shape [`xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L114082):**

  ```lm2
  document\xml\libxml2\xmlSwitchToEncoding(input_ctxt input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can be used to enforce the encoding of chunks passed
  to #xmlParseChunk.

  </details>

  **C implementation:** [parserInternals.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1474)

  Source: [parserInternals.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1463) · [parserInternals.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-286) · [LMX adapter: document.lm2:114073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114073)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59c955ebd940bd6a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108192)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108192):**

  ```lm2
  document\xml\libxml2\xmlThrDefGetWarningsDefaultValue(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlParserOption XML_PARSE_NOWARNING.

  </details>

  **C implementation:** [globals.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-917)

  Source: [globals.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-909) · [parser.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1444) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_455a5058a4b89c65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108206)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108206):**

  ```lm2
  document\xml\libxml2\xmlThrDefKeepBlanksDefaultValue(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Whitespace is kept by default. Use xmlParserOption
  XML_PARSE_NOBLANKS to remove whitespace.

  </details>

  **C implementation:** [globals.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-989)

  Source: [globals.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-980) · [parser.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1432) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc2e9659e030a648).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108211)

  **Call shape [`xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108211):**

  ```lm2
  document\xml\libxml2\xmlThrDefLineNumbersDefaultValue(input_v)
  ```

  **C implementation:** [globals.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1006)

  Source: [parser.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1438) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_27a21dd02a1d7452).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108225)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108225):**

  ```lm2
  document\xml\libxml2\xmlThrDefPedanticParserDefaultValue(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlParserOption XML_PARSE_PEDANTIC.

  </details>

  **C implementation:** [globals.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1035)

  Source: [globals.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1027) · [parser.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1435) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cefbfbbfe618fab1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117117)

  #xmlUnlockLibrary is used to release a re-entrant lock on the libxml2 library.

  **Call shape [`xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L117117):**

  ```lm2
  document\xml\libxml2\xmlUnlockLibrary()
  ```

  **C implementation:** [threads.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-304)

  Source: [threads.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fthreads.c&lang=en#line-299) · [threads.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fthreads.h&lang=en#line-61) · [LMX adapter: document.lm2:117052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d9a9b4bf6cb93e5b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
