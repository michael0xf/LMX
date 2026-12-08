# HTML documents

HTML documents — the Hubbub and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\html`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Hubbub | [Help](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L62138) | Tokenize and build HTML trees incrementally, using parser options and synchronous callbacks. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L62306) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62378)

  Create a parser context to read from a file.

  **Result:** the new parser context or NULL if a memory allocation failed.

  **Call shape [`htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62378):**

  ```lm2
  document\html\libxml2\htmlCreateFileParserCtxt(input_filename input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5322)

  Source: [HTMLparser.c:5307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5307) · [HTMLparser.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8393bec132e885e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62505)

  Create a parser context for an HTML in-memory document. The input buffer must not contain any terminating null bytes.

  **Result:** the new parser context or NULL

  **Call shape [`htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62505):**

  ```lm2
  document\html\libxml2\htmlCreateMemoryParserCtxt(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4681)

  Source: [HTMLparser.c:4670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4670) · [HTMLparser.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c226153d6de3468).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62820)

  Interfaces for the Push mode.

  **Result:** the new parser context or NULL if a memory allocation
  failed.

  **Call shape [`htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62820):**

  ```lm2
  document\html\libxml2\htmlCreatePushParserCtxt(input_sax input_user_data input_chunk input_size input_filename input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5218)

  Source: [HTMLparser.c:5205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5205) · [HTMLparser.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8af7ab2f6a3d1dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L63295)

  Reset a parser context

  **Call shape [`htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L63295):**

  ```lm2
  document\html\libxml2\htmlCtxtReset(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5491)

  Source: [HTMLparser.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5483) · [HTMLparser.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9a749a3cfdd86f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L62764)

  Applies the options to the parser context. Unset options are cleared.

  **Result:** 0 in case of success, the set of unknown or unimplemented options
  in case of error.

  **Call shape [`htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L62764):**

  ```lm2
  document\html\libxml2\htmlCtxtSetOptions(input_ctxt input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5567)

  Source: [HTMLparser.c:5553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5553) · [HTMLparser.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_54666ed822a6148a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L62772)

  Applies the options to the parser context. The following options are never cleared and can only be enabled:

  **Result:** 0 in case of success, the set of unknown or unimplemented options
  in case of error.

  **Call shape [`htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L62772):**

  ```lm2
  document\html\libxml2\htmlCtxtUseOptions(input_ctxt input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5593)

  Source: [HTMLparser.c:5572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5572) · [HTMLparser.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fc747a640127d44a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63301)

  Free all the memory used by a parser context. However the parsed document in `ctxt->myDoc` is not freed.

  **Call shape [`htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63301):**

  ```lm2
  document\html\libxml2\htmlFreeParserCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4583)

  Source: [HTMLparser.c:4576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4576) · [HTMLparser.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ad7ae0db4d717ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63180)

  Allocate and initialize a new HTML parser context.

  **Result:** the htmlParserCtxt or NULL in case of allocation error

  **Call shape [`htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L63180):**

  ```lm2
  document\html\libxml2\htmlNewParserCtxt()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [HTMLparser.c:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4603)

  Source: [HTMLparser.c:4588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4588) · [HTMLparser.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d8fb9ada012a8a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62681)

  Allocate and initialize a new HTML SAX parser context. If `userData` is NULL, the parser context will be passed as user data.

  **Result:** the htmlParserCtxt or NULL in case of allocation error

  **Call shape [`htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L62681):**

  ```lm2
  document\html\libxml2\htmlNewSAXParserCtxt(input_sax input_userData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4624)

  Source: [HTMLparser.c:4608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4608) · [HTMLparser.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59fef8f394eab9e5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62215)

  Create a hubbub parser

  **Result:** HUBBUB_OK on success,
  HUBBUB_BADPARM on bad parameters,
  HUBBUB_NOMEM on memory exhaustion,
  HUBBUB_BADENCODING if `enc` is unsupported

  **Call shape [`hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L62215):**

  ```lm2
  document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-41)

  Source: [parser.c:30](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L30) · [parser.h:66](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_86a323297ca71ae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_create](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L67)

- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62289)

  Destroy a hubbub parser

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L62289):**

  ```lm2
  document\html\libhubbub\hubbub_parser_destroy(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-102)

  Source: [parser.c:96](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L96) · [parser.h:69](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_8d1840bcbefef2a3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_destroy](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L70)

- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62270)

  Read the document charset

  **Result:** Pointer to charset name (constant; do not free), or NULL if unknown

  **Call shape [`hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L62270):**

  ```lm2
  document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-305)

  Source: [parser.c:298](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L298) · [parser.h:101](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_e2784a553a9c62f1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_read_charset](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L102)

- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62256)

  Configure a hubbub parser

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L62256):**

  ```lm2
  document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-126)

  Source: [parser.c:118](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L118) · [parser.h:72](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_53e6c2b008cdd53d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_setopt](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L73)

### Parsing documents and chunks

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L62798)

  Parse an HTML document and return the resulting document tree.

  **Result:** the resulting document tree or NULL

  **Call shape [`htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L62798):**

  ```lm2
  document\html\libxml2\htmlCtxtParseDocument(input_ctxt input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5622)

  Source: [HTMLparser.c:5612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5612) · [HTMLparser.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11f1ae941b26a5e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63109)

  Parse an HTML in-memory document and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L63109):**

  ```lm2
  document\html\libxml2\htmlCtxtReadDoc(input_ctxt input_cur input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5850)

  Source: [HTMLparser.c:5837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5837) · [HTMLparser.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed04e8707b462b55).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63089)

  Parse an HTML from a file descriptor and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L63089):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFd(input_ctxt input_fd input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5950)

  Source: [HTMLparser.c:5934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5934) · [HTMLparser.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb909daa38e0818c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63047)

  Parse an HTML file from the filesystem, the network or a user-defined resource loader.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L63047):**

  ```lm2
  document\html\libxml2\htmlCtxtReadFile(input_ctxt input_filename input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5882)

  Source: [HTMLparser.c:5869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5869) · [HTMLparser.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1b903145c34b1de2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63133)

  Parse an HTML document from I/O functions and source and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L63133):**

  ```lm2
  document\html\libxml2\htmlCtxtReadIO(input_ctxt input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5983)

  Source: [HTMLparser.c:5968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5968) · [HTMLparser.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_31f4aada4be6f0d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63069)

  Parse an HTML in-memory document and build a tree. The input buffer must not contain any terminating null bytes.

  **Result:** the resulting document tree

  **Call shape [`htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L63069):**

  ```lm2
  document\html\libxml2\htmlCtxtReadMemory(input_ctxt input_buffer input_size input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5915)

  Source: [HTMLparser.c:5900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5900) · [HTMLparser.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e8940987c859ecda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L62750)

  Parse a chunk of memory in push parser mode.

  **Result:** an xmlParserErrors code (0 on success).

  **Call shape [`htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L62750):**

  ```lm2
  document\html\libxml2\htmlParseChunk(input_ctxt input_chunk input_size input_terminate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5157)

  Source: [HTMLparser.c:5134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5134) · [HTMLparser.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_672df058f269aa56).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62695)

  Parse an HTML in-memory document and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62695):**

  ```lm2
  document\html\libxml2\htmlParseDoc(input_cur input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5302)

  Source: [HTMLparser.c:5289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5289) · [HTMLparser.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81286061657f6dc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63286)

  Parse an HTML document and invoke the SAX handlers. This is useful if you're only interested in custom SAX callbacks. If you want a document tree, use #htmlCtxtParseDocument.

  **Result:** 0, -1 in case of error.

  **Call shape [`htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L63286):**

  ```lm2
  document\html\libxml2\htmlParseDocument(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4397)

  Source: [HTMLparser.c:4388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4388) · [HTMLparser.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ad5b75884791da72).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63274)

  This is kept for compatibility with previous code versions

  **Call shape [`htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L63274):**

  ```lm2
  document\html\libxml2\htmlParseElement(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:4307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-4307)

  Source: [HTMLparser.c:4299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L4299) · [HTMLparser.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1dd78901faf0e1aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L62391)

  Parse an HTML file and build a tree.

  **Result:** the resulting document tree

  **Call shape [`htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L62391):**

  ```lm2
  document\html\libxml2\htmlParseFile(input_filename input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5401)

  Source: [HTMLparser.c:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5392) · [HTMLparser.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_63fb2f2c9da20a24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L62713)

  Convenience function to parse an HTML document from a zero-terminated string.

  **Result:** the resulting document tree.

  **Call shape [`htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L62713):**

  ```lm2
  document\html\libxml2\htmlReadDoc(input_cur input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5666)

  Source: [HTMLparser.c:5653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5653) · [HTMLparser.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_87eccb35e77d2c9f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L62592)

  Convenience function to parse an HTML document from a file descriptor.

  **Result:** the resulting document tree

  **Call shape [`htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L62592):**

  ```lm2
  document\html\libxml2\htmlReadFd(input_fd input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5778)

  Source: [HTMLparser.c:5762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5762) · [HTMLparser.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3bd21c478838235).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L62470)

  Convenience function to parse an HTML file from the filesystem, the network or a global user-defined resource loader.

  **Result:** the resulting document tree.

  **Call shape [`htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L62470):**

  ```lm2
  document\html\libxml2\htmlReadFile(input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5701)

  Source: [HTMLparser.c:5689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5689) · [HTMLparser.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34acf63c3ecc1941).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63155)

  Convenience function to parse an HTML document from I/O functions and context.

  **Result:** the resulting document tree

  **Call shape [`htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L63155):**

  ```lm2
  document\html\libxml2\htmlReadIO(input_ioread input_ioclose input_ioctx input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5814)

  Source: [HTMLparser.c:5799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5799) · [HTMLparser.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7a3144acdb46a0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L62526)

  Convenience function to parse an HTML document from memory. The input buffer must not contain any terminating null bytes.

  **Result:** the resulting document tree

  **Call shape [`htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L62526):**

  ```lm2
  document\html\libxml2\htmlReadMemory(input_buffer input_size input_URL input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5736)

  Source: [HTMLparser.c:5722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5722) · [HTMLparser.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8de8fd71e53ca73c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62732)

  Parse an HTML in-memory document. If sax is not NULL, use the SAX callbacks to handle parse events. If sax is NULL, fallback to the default DOM behavior and return a tree.

  **Result:** the resulting document tree unless SAX is NULL or the document is
  not well formed.

  **Call shape [`htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L62732):**

  ```lm2
  document\html\libxml2\htmlSAXParseDoc(input_cur input_encoding input_sax input_userData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5265)

  Source: [HTMLparser.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5249) · [HTMLparser.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4bb4b6c3b7f9c1d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L62490)

  parse an HTML file and build a tree. Automatic support for ZLIB/Compress compressed document is provided by default if found at compile-time. It use the given SAX function block to handle the parsing callback. If sax is NULL, fallback to the default DOM tree building routines.

  **Result:** the resulting document tree unless SAX is NULL or the document is
  not well formed.

  **Call shape [`htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L62490):**

  ```lm2
  document\html\libxml2\htmlSAXParseFile(input_filename input_encoding input_sax input_userData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5366)

  Source: [HTMLparser.c:5349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5349) · [HTMLparser.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7c7622ba7fcaac8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62282)

  Inform the parser that the last chunk of data has been parsed

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L62282):**

  ```lm2
  document\html\libhubbub\hubbub_parser_completed(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-279)

  Source: [parser.c:273](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L273) · [parser.h:98](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_4cd886a8d69706ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_completed](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L99)

- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62231)

  Insert a chunk of data into a hubbub parser input stream

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L62231):**

  ```lm2
  document\html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-218)

  Source: [parser.c:206](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L206) · [parser.h:82](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_08a5921e4bfab31c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_insert_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L96)

- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62240)

  This data is encoded in the input charset

  **Result:** HUBBUB_OK on success, appropriate error otherwise

  **Call shape [`hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L62240):**

  ```lm2
  document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-235)

  Source: [parser.c:227](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L227) · [parser.h:78](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_23415260c32947c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_parse_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L79)

<a id="example-capi_4cd886a8d69706ad"></a>
#### Call template: `document\html\hubbub_parser_completed`

Complete parsing <p>LMX</p> and receive exactly one EOF token.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\html\libhubbub\hubbub_parser: parser
        return: document\html\libhubbub\hubbub_error
        run:
            return: document\html\hubbub_parser_completed(parser)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `parser` | Live UTF-8 hubbub parser with an admitted token handler installed through HUBBUB_PARSER_TOKEN_HANDLER, after successfully feeding exactly the bytes <p>LMX</p>; completion has not been called before. |

Conditions of this example:

- The synchronous token handler records token data immediately and returns HUBBUB_OK; it does not keep borrowed pointers beyond their valid callback lifetime.
- Admit a hubbub_error ordinal observer, keep parser and handler state live, and destroy the parser after checks.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the fixture token-handler count for HUBBUB_TOKEN_EOF after exactly one completion call. | `1` |
| Compare the accumulated character-token bytes to ASCII LMX, independently of how the parser chunks tokens. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L54) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lm2#L79)

Test execution status: `NOT_RUN`.

### Elements, attributes and character references

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Element/attribute names for HTML-model checks, or text for entity conversion. Inlen/outlen bounds input/output and returns processed lengths in converters. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L62666)

  Using htmlElemDesc rather than name here, to emphasise the fact that otherwise there's a lookup overhead

  **Call shape [`htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L62666):**

  ```lm2
  document\html\libxml2\htmlAttrAllowed(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5457)

  Source: [HTMLparser.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L380) · [HTMLparser.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d290060082c8b3e9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L62910)

  The HTML DTD allows a tag to implicitly close other tags. The list is kept in htmlStartClose array. This function checks if the element or one of it's children would autoclose the given tag.

  **Result:** 1 if autoclose, 0 otherwise

  **Call shape [`htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L62910):**

  ```lm2
  document\html\libxml2\htmlAutoCloseTag(input_doc input_name input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1438)

  Source: [HTMLparser.c:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1424) · [HTMLparser.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f853e8ad985646c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L62651)

  **Call shape [`htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L62651):**

  ```lm2
  document\html\libxml2\htmlElementAllowedHere(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5430)

  Source: [HTMLparser.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L386) · [HTMLparser.c:5430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f28a22cf311da822).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63192)

  **Call shape [`htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L63192):**

  ```lm2
  document\html\libxml2\htmlElementStatusHere(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5443)

  Source: [HTMLparser.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L388) · [HTMLparser.c:5443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b25acf0a3821f4ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L62862)

  Take a block of UTF-8 chars in and try to convert it to an ASCII plus HTML entities block of chars out.

  **Result:** 0 if success, -2 if the transcoding fails, or -1 otherwise
  The value of `inlen` after return is the number of octets consumed
  as the return value is positive, else unpredictable.
  The value of `outlen` after return is the number of octets consumed.

  **Call shape [`htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L62862):**

  ```lm2
  document\html\libxml2\htmlEncodeEntities(input_out input_outlen input_in input_inlen input_quoteChar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2053)

  Source: [HTMLparser.c:2036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L2036) · [HTMLparser.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c524fcd50efe970).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63243)

  Lookup the given entity in EntitiesTable

  **Result:** the associated htmlEntityDesc if found, NULL otherwise.

  **Call shape [`htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L63243):**

  ```lm2
  document\html\libxml2\htmlEntityLookup(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1894)

  Source: [HTMLparser.c:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1883) · [HTMLparser.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16d58fa24bc5d4dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L63325)

  Lookup the given entity in EntitiesTable

  **Result:** the associated htmlEntityDesc if found, NULL otherwise.

  **Call shape [`htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L63325):**

  ```lm2
  document\html\libxml2\htmlEntityValueLookup(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1925)

  Source: [HTMLparser.c:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1914) · [HTMLparser.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e79d9d41fda12bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L62453)

  Set and return the previous value for handling HTML omitted tags.

  **Result:** the last value for 0 for no handling, 1 for auto insertion.

  **Call shape [`htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L62453):**

  ```lm2
  document\html\libxml2\htmlHandleOmittedElem(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5415)

  Source: [HTMLparser.c:5405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5405) · [HTMLparser.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4468d0dba82a2fb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63170)

  There is only few public functions.

  **Call shape [`htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L63170):**

  ```lm2
  document\html\libxml2\htmlInitAutoClose()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [HTMLparser.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1245)

  Source: [HTMLparser.c:1241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1241) · [HTMLparser.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_051ff4681a148e3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L62957)

  The HTML DTD allows a tag to implicitly close other tags. The list is kept in htmlStartClose array. This function checks if a tag is autoclosed by one of it's child

  **Result:** 1 if autoclosed, 0 otherwise

  **Call shape [`htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L62957):**

  ```lm2
  document\html\libxml2\htmlIsAutoClosed(input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1464)

  Source: [HTMLparser.c:1452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1452) · [HTMLparser.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db9c43b7f028951b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63232)

  Check if an attribute is of content type Script

  **Result:** 1 is the attribute is a script 0 otherwise

  **Call shape [`htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L63232):**

  ```lm2
  document\html\libxml2\htmlIsScriptAttribute(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1568)

  Source: [HTMLparser.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1559) · [HTMLparser.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0b2f5e39c4f7b3b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L62969)

  **Call shape [`htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L62969):**

  ```lm2
  document\html\libxml2\htmlNodeStatus(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-5472)

  Source: [HTMLparser.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L390) · [HTMLparser.c:5472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L5472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5eb083bf48cb1e56).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63264)

  **Call shape [`htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L63264):**

  ```lm2
  document\html\libxml2\htmlParseCharRef(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-3414)

  Source: [HTMLparser.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb45d178916ffdae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L62784)

  **Call shape [`htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L62784):**

  ```lm2
  document\html\libxml2\htmlParseEntityRef(input_ctxt input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2858)

  Source: [HTMLparser.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1b998525c62ee99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63254)

  Lookup the HTML tag in the ElementTable

  **Result:** the related htmlElemDesc or NULL if not found.

  **Call shape [`htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L63254):**

  ```lm2
  document\html\libxml2\htmlTagLookup(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1265)

  Source: [HTMLparser.c:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1256) · [HTMLparser.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34f49b53634b8f84).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L62840)

  Take a block of UTF-8 chars in and try to convert it to an ASCII plus HTML entities block of chars out.

  **Result:** 0 if success, -2 if the transcoding fails, or -1 otherwise
  The value of `inlen` after return is the number of octets consumed
  as the return value is positive, else unpredictable.
  The value of `outlen` after return is the number of octets consumed.

  **Call shape [`htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L62840):**

  ```lm2
  document\html\libxml2\htmlUTF8ToHtml(input_out input_outlen input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-1952)

  Source: [HTMLparser.c:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L1936) · [HTMLparser.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c11e7de2ea85a2a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-serialization"></a>
## HTML output

Serialization writes a document or node to memory, a file or an output stream. Formatting and encoding are selected separately from tree content.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Serialization destination: a file, stream or returned buffer/length. Encoding/format/options controls representation; depth sets the node’s initial output level. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L62997)

  **Call shape [`htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L62997):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpFormatOutput(input_buf input_cur input_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1159)

  Source: [HTMLtree.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c731cf166741cf73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L62982)

  **Call shape [`htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L62982):**

  ```lm2
  document\html\libxml2\htmlDocContentDumpOutput(input_buf input_cur input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1175)

  Source: [HTMLtree.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efccc1b94bd67996).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L62606)

  Serialize an HTML document to an open `FILE`.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L62606):**

  ```lm2
  document\html\libxml2\htmlDocDump(input_f input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1205)

  Source: [HTMLtree.c:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1186) · [HTMLtree.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3a5bf4c89e476eb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L62925)

  Same as #htmlDocDumpMemoryFormat with `format` set to 1 which is typically undesired. Also see the warnings there. Use of this function is DISCOURAGED in favor of #htmlDocContentDumpFormatOutput.

  **Call shape [`htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L62925):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemory(input_cur input_mem input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-651)

  Source: [HTMLtree.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L640) · [HTMLtree.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_32961f78c865db65).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L62942)

  Serialize an HTML node to a memory, also returning the size of the result. It's up to the caller to free the memory.

  **Call shape [`htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L62942):**

  ```lm2
  document\html\libxml2\htmlDocDumpMemoryFormat(input_cur input_mem input_size input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-602)

  Source: [HTMLtree.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L587) · [HTMLtree.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12cfd49e6d4a9b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L62878)

  Serialize an HTML node to an xmlBuffer. Always uses UTF-8.

  **Result:** the number of bytes written or -1 in case of error

  **Call shape [`htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L62878):**

  ```lm2
  document\html\libxml2\htmlNodeDump(input_buf input_doc input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-511)

  Source: [HTMLtree.c:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L502) · [HTMLtree.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af4115cfda5bbee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L62621)

  Same as #htmlNodeDumpFileFormat with `format` set to 1 which is typically undesired. Use of this function is DISCOURAGED in favor of #htmlNodeDumpFileFormat.

  **Call shape [`htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L62621):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFile(input_out input_doc input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-583)

  Source: [HTMLtree.c:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L573) · [HTMLtree.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_14ee6c5bfc4105f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62639)

  **Call shape [`htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62639):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFileFormat(input_out input_doc input_cur input_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-548)

  Source: [HTMLtree.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3d54f6a39afe1df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63029)

  **Call shape [`htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L63029):**

  ```lm2
  document\html\libxml2\htmlNodeDumpFormatOutput(input_buf input_doc input_cur input_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1128)

  Source: [HTMLtree.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bca5c497b46a5686).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63012)

  **Call shape [`htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L63012):**

  ```lm2
  document\html\libxml2\htmlNodeDumpOutput(input_buf input_doc input_cur input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1145)

  Source: [HTMLtree.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8b4eb78c9f6bff90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L62540)

  Serialize an HTML document to a file.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L62540):**

  ```lm2
  document\html\libxml2\htmlSaveFile(input_filename input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1243)

  Source: [HTMLtree.c:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1229) · [HTMLtree.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed6778065df8e8b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L62556)

  Serialize an HTML document to a file.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L62556):**

  ```lm2
  document\html\libxml2\htmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1308)

  Source: [HTMLtree.c:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1295) · [HTMLtree.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d0119b3a4c861ae0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62574)

  Serialize an HTML document to a file using a given encoding.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L62574):**

  ```lm2
  document\html\libxml2\htmlSaveFileFormat(input_filename input_cur input_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-1266)

  Source: [HTMLtree.c:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L1247) · [HTMLtree.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59a27fc74244c192).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-tree"></a>
## Tree, elements and properties

A document holds HTML structure and encoding information. Helpers identify tag and attribute properties; error facilities report parsing outcomes.

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Document/DTD identifiers, encoding and an HTML error code for diagnostic text. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63164)

  **Call shape [`htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L63164):**

  ```lm2
  document\html\libxml2\htmlDefaultSAXHandlerInit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SAX2.c:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-2838)

  Source: [SAX2.c:2833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L2833) · [SAX2.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3037e19b85c044a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63313)

  Look up and encoding declaration in the meta tags.

  **Result:** the encoding ot NULL if not found.

  **Call shape [`htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L63313):**

  ```lm2
  document\html\libxml2\htmlGetMetaEncoding(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-264)

  Source: [HTMLtree.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L253) · [HTMLtree.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_988e44ca2edb0836).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63225)

  Determine if a given attribute is a boolean attribute. This doesn't handle HTML5.

  **Result:** false if the attribute is not boolean, true otherwise.

  **Call shape [`htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L63225):**

  ```lm2
  document\html\libxml2\htmlIsBooleanAttr(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-361)

  Source: [HTMLtree.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L351) · [HTMLtree.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_30d6fec7ef74dd90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63206)

  Creates a new HTML document

  **Result:** a new document

  **Call shape [`htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L63206):**

  ```lm2
  document\html\libxml2\htmlNewDoc(input_URI input_ExternalID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2279)

  Source: [HTMLparser.c:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L2271) · [HTMLtree.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae9c41d03439067e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63214)

  Creates a new HTML document without a DTD node if `URI` and `publicId` are NULL

  **Result:** a new document, do not initialize the DTD if not provided

  **Call shape [`htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L63214):**

  ```lm2
  document\html\libxml2\htmlNewDocNoDtD(input_URI input_ExternalID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLparser.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLparser.c&lang=en#line-2229)

  Source: [HTMLparser.c:2220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c#L2220) · [HTMLtree.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_768c5290e505c981).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L62893)

  Creates or updates a meta tag with an encoding declaration.

  **Result:** 0 in case of success, 1 if no head element was found or
  arguments are invalid and -1 if memory allocation failed.

  **Call shape [`htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L62893):**

  ```lm2
  document\html\libxml2\htmlSetMetaEncoding(input_doc input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [HTMLtree.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FHTMLtree.c&lang=en#line-299)

  Source: [HTMLtree.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/HTMLtree.c#L288) · [HTMLtree.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1889663e66243c7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62168)

  Convert a hubbub error value to a string

  **Result:** Pointer to string representation of error, or NULL if unknown.

  **Call shape [`hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L62168):**

  ```lm2
  document\html\libhubbub\hubbub_error_to_string(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

  Source: [errors.c:12](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/utils/errors.c#L12) · [errors.h:34](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#method-capi_17cca74c4d6d4e21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_error_to_string](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L35)

[All operator groups](../operators.en.md)
