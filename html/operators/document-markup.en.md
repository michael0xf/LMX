# Document markup

Document markup — the Expat, ezXML, Gumbo, MD4C and yxml libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\markup`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ezXML | [Help](../../docs/core_catalog/bindings/documents_ezxml.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68138) | Parse XML into trees with borrowed attribute/text strings. |
| Gumbo | [Help](../../docs/core_catalog/bindings/documents_gumbo.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68408) | HTML5 document parsing and bounded string/vector helpers. |
| MD4C | [Help](../../docs/core_catalog/bindings/documents_md4c.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68660) | Markdown parsing through synchronous block, span and text callbacks. |
| yxml | [Help](../../docs/core_catalog/bindings/documents_yxml.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68745) | Parse XML one byte at a time with caller-owned parser and stack storage. |
| Expat | [Help](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66771) | Streaming XML parsing with handlers for elements with attributes and character data. |

## Contents

- [Markup parsing](#purpose-parsing)
- [Nodes and traversal](#purpose-nodes)
- [Handlers, text and positions](#purpose-rendering)
- [Extensions, options and resources](#purpose-configuration)

<a id="purpose-parsing"></a>
## Markup parsing

Expat and yxml parse XML, MD4C parses Markdown, and Gumbo parses HTML. Streaming handlers receive events as input arrives; tree-building interfaces return a document object.

| Arguments | Meaning and use |
| --- | --- |
| `parser`, `context`, `options` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `len`, `isFinal`, `s`, `buffer`, `text`, `size`, `buffer_length`, `userdata` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `encoding`, `namespaceSeparator`, `handler`, `memsuite` | Event callbacks and their state, encoding and Expat’s namespace-name separator. Memsuite supplies compatible parser allocators. |

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67868)

  **Call shape [`XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67868):**

  ```lm2
  document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1719)

  Source: [expat.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_c0746902cd2ae0dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67589)

  **Call shape [`XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67589):**

  ```lm2
  document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2346)

  Source: [expat.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L786)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_05824a9ffe42e3ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67605)

  **Call shape [`XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67605):**

  ```lm2
  document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2357)

  Source: [expat.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_5e8706ef1c7c4a01).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67767)

  **Call shape [`XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67767):**

  ```lm2
  document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2606)

  Source: [expat.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0b4f821583baddb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67908)

  **Upstream usage excerpt:**

  ```c
      return 1;
    }

    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67908):**

  ```lm2
  document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2619)

  Source: [expat.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L804) · [elements.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_49d7a904d935c5d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67987)

  **Upstream usage excerpt:**

  ```c
    *depthPtr -= 1;
  }

  int
  main(void) {
    XML_Parser parser = XML_ParserCreate(NULL);
    XML_Bool done;
    size_t depth = 0;

    if (! parser) {
      fprintf(stderr, "Couldn't allocate memory for parser\n");
      return 1;
    }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67987):**

  ```lm2
  document\markup\expat\XML_ParserCreate(input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1083)

  Source: [expat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L262) · [elements.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_4ee9f74c4d42665e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67938)

  **Call shape [`XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67938):**

  ```lm2
  document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1088)

  Source: [expat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_86661bd30cfac284).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L67952)

  **Call shape [`XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L67952):**

  ```lm2
  document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1313)

  Source: [expat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_62bc54b9f78c93c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67032)

  **Upstream usage excerpt:**

  ```c

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
    }

    const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);

    if (ferror(stdin)) {
      fprintf(stderr, "Read error\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67032):**

  ```lm2
  document\markup\expat\XML_ParserFree(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1904)

  Source: [expat.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1031) · [elements.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_f0c0f3421de2450d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67843)

  **Call shape [`XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67843):**

  ```lm2
  document\markup\expat\XML_ParserReset(input_parser input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1626)

  Source: [expat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_4d8855cb3ef63ed4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L66968)

  **Call shape [`XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L66968):**

  ```lm2
  document\markup\expat\XML_ResumeParser(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2881)

  Source: [expat.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L853)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_fb0a37ff6a66a134).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67260)

  **Call shape [`XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67260):**

  ```lm2
  document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3440)

  Source: [expat.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1151)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8bf773e1af9d9c4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67562)

  **Call shape [`XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67562):**

  ```lm2
  document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2164)

  Source: [expat.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_5ea75af69220e706).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67271)

  **Upstream usage excerpt:**

  ```c
                           XML_Content *model) {
    XML_Parser parser = userData;
    const bool success = dumpContentModel(name, model);
    XML_FreeContentModel(parser, model);
    if (! success) {
      XML_StopParser(parser, /* resumable= */ XML_FALSE);
    }
  }

  int
  main(void) {
    XML_Parser parser = XML_ParserCreate(NULL);
    XML_Bool done;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67271):**

  ```lm2
  document\markup\expat\XML_StopParser(input_parser input_resumable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2845)

  Source: [expat.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L838) · [element_declarations.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0295af201fc02376).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67037)

  **Call shape [`XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67037):**

  ```lm2
  document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1984)

  Source: [expat.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e8720628062353ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68219)

  A wrapper for ezxml_parse_str() that accepts a file descriptor. First attempts to mem map the file. Failing that, reads the file into memory. Returns NULL on failure.

  **Call shape [`ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68219):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fd(input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-626)

  Source: [ezxml.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L623) · [ezxml.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e05c0ef009c8dde9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68147)

  a wrapper for ezxml_parse_fd() that accepts a file name

  **Call shape [`ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68147):**

  ```lm2
  document\markup\ezxml\ezxml_parse_file(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-656)

  Source: [ezxml.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L655) · [ezxml.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_465a455d60beba97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68369)

  Wrapper for ezxml_parse_str() that accepts a file stream. Reads the entire stream into memory and then parses it. For xml files, use ezxml_parse_file() or ezxml_parse_fd()

  **Call shape [`ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68369):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fp(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-605)

  Source: [ezxml.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L602) · [ezxml.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_1db9d26b8a0fa878).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68357)

  Given a string of xml data and its length, parses it and creates an ezxml structure. For efficiency, modifies the data by adding null terminators and decoding ampersand sequences. If you don't want this, copy the data and pass in the copy. Returns NULL on failure.

  **Call shape [`ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68357):**

  ```lm2
  document\markup\ezxml\ezxml_parse_str(input_s input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-470)

  Source: [ezxml.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L469) · [ezxml.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_fda3a8e750816438).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68510)

  Parses a buffer of UTF8 text into an GumboNode parse tree. The buffer must live at least as long as the parse tree, as some fields (eg. original_text) point directly into the original buffer.

  **Call shape [`gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68510):**

  ```lm2
  document\markup\gumbo\gumbo_parse(input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4066)

  Source: [gumbo.h:648](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L648) · [gumbo.h:655](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_c9ebbb232ddc24bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_parse](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)

- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68562)

  Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.

  **Upstream usage excerpt:**

  ```c
    }

    char* input;
    int input_length;
    read_file(fp, &input, &input_length);
    GumboOutput* output = gumbo_parse_with_options(
        &kGumboDefaultOptions, input, input_length);
    const char* title = find_title(output->root);
    printf("%s\n", title);
    gumbo_destroy_output(&kGumboDefaultOptions, output);
    free(input);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: HTML-файл пользователя.

  **Call shape [`gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68562):**

  ```lm2
  document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4071)

  Source: [gumbo.h:657](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L657) · [gumbo.h:661](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_53d532c4109be566).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_parse_with_options](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661)

- [`document\markup\md_parse`](../../docs/core_catalog/bindings/document.lm2#L68738)

  Parse the Markdown document stored in the string 'text' of size 'size'. The parser provides callbacks to be called during the parsing so the caller can render the document on the screen or convert the Markdown to another format.

  **Call shape [`md_parse`](../../docs/core_catalog/bindings/document.lm2#L68738):**

  ```lm2
  document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md4c.c:7339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=en#line-7339)

  Source: [md4c.c:7334](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.c#L7334) · [md4c.h:479](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_md4c.md#method-capi_30bf1b1fd3228f1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown) · [Repository: md4c: md_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)

- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68770)

  **Call shape [`yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68770):**

  ```lm2
  document\markup\yxml\yxml_parse(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [yxml.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-335)

  Source: [yxml.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L134) · [yxml.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_97192bcdb93d77e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Call template: `document\markup\md_parse`

Parse the three-byte Markdown heading # H with callbacks that accept every event.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\markup\md4c\const_MD_CHAR: text
        document\markup\md4c\MD_SIZE: size
        @document\markup\md4c\const_MD_PARSER: parser
        @: userdata
        return: int
        run:
            return: document\markup\md_parse(text size parser userdata)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `text` | `"# H"` — A readable three-byte Markdown source. |
| `size` | `3` — Source byte length. |
| `parser` | An MD_PARSER with abi_version = 0, flags = 0 and valid synchronous callbacks that return 0 for every event. |
| `userdata` | A live callback collector recording block/span/text events. |

Conditions of this example:

- Register all required callbacks for the entire parse; they may collect events but cannot substitute asynchronous Message for a required immediate C status return.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the number of recorded parser callbacks for this parse. | `5` |
| Read the level of the single entered MD_BLOCK_H event. | `1` |
| Read the concatenated MD_TEXT_NORMAL bytes inside the heading. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[72]` |
| Return 1 only for this recorded order: enter DOC, enter H, text NORMAL, leave H, leave DOC. Observe the callback log, not a prefilled success flag. | `1` |

[LMX example](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L69) · [LMX test](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L109)

Test execution status: `NOT_RUN`.

<a id="purpose-nodes"></a>
## Nodes and traversal

An ezXML tree supports finding or adding child elements. Expat reports attribute declarations to a handler and exposes parser-feature descriptions.

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `name`, `off` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L67969)

  **Call shape [`XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L67969):**

  ```lm2
  document\markup\expat\XML_GetFeatureList()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlparse.c:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3272)

  Source: [expat.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_11b025eec4a97283).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67248)

  **Call shape [`XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67248):**

  ```lm2
  document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2247)

  Source: [expat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e8787e17092ed803).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68300)

  Adds a child tag. off is the offset of the child tag relative to the start of the parent tag's character content. Returns the child tag.

  **Call shape [`ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68300):**

  ```lm2
  document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-892)

  Source: [ezxml.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L890) · [ezxml.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_5e5993d402406093).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68244)

  returns the first child tag (one level deeper) with the given name or NULL if not found

  **Call shape [`ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68244):**

  ```lm2
  document\markup\ezxml\ezxml_child(input_xml input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-60)

  Source: [ezxml.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L75) · [ezxml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_992928b90745f64e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

<a id="purpose-rendering"></a>
## Handlers, text and positions

Expat handlers receive parsing events, while position and error queries describe parser state. ezXML reads, modifies and serializes an XML tree; md_html converts Markdown to HTML.

### Event handlers and parser settings

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `handler`, `start`, `end`, `userData`, `encodingHandlerData`, `arg`, `encoding` | Event callbacks and their state, encoding and Expat’s namespace-name separator. Memsuite supplies compatible parser allocators. |
| `property`, `value`, `activationThresholdBytes`, `maximumAmplificationFactor`, `hash_salt`, `entropy`, `parsing`, `do_nst` | A parser property/value, amplification limit, hash salt and DTD/namespace settings. ThresholdBytes counts input bytes. |

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67027)

  **Call shape [`XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67027):**

  ```lm2
  document\markup\expat\XML_DefaultCurrent(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3119)

  Source: [expat.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_5e236de9a4cbdf48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67920)

  **Call shape [`XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67920):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3417)

  Source: [expat.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_a767b61602670e98).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67725)

  **Call shape [`XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67725):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3393)

  Source: [expat.h:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2592bf059f378030).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67832)

  **Call shape [`XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67832):**

  ```lm2
  document\markup\expat\XML_SetBase(input_parser input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2026)

  Source: [expat.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L758)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_aaffce21d516dc3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67926)

  **Call shape [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67926):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3365)

  Source: [expat.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1135)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_48901735b112caa2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67731)

  **Call shape [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67731):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3341)

  Source: [expat.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_40989275a185221d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67466)

  **Call shape [`XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67466):**

  ```lm2
  document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2102)

  Source: [expat.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_728d60d2550eb950).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67293)

  **Call shape [`XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67293):**

  ```lm2
  document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2082)

  Source: [expat.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_c6799fae3f8c5fa1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67304)

  **Call shape [`XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67304):**

  ```lm2
  document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2096)

  Source: [expat.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_be0afb9d2301c46f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67315)

  **Call shape [`XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67315):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2126)

  Source: [expat.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dd25818782d71bf5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67321)

  **Call shape [`XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67321):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2134)

  Source: [expat.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1336f1937a8971c3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67490)

  **Call shape [`XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67490):**

  ```lm2
  document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2142)

  Source: [expat.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7ebb3ba4a5a246bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67332)

  **Upstream usage excerpt:**

  ```c
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }

  XML_SetUserData(parser, parser);
  XML_SetElementDeclHandler(parser, handleElementDeclaration);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67332):**

  ```lm2
  document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2241)

  Source: [expat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L219) · [element_declarations.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3bfa2aea74fd02d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67514)

  **Upstream usage excerpt:**

  ```c
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }

  XML_SetUserData(parser, &depth);
  XML_SetElementHandler(parser, startElement, endElement);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67514):**

  ```lm2
  document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2061)

  Source: [expat.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L579) · [elements.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e2aa41854eb3787).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67854)

  **Call shape [`XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67854):**

  ```lm2
  document\markup\expat\XML_SetEncoding(input_parser input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1693)

  Source: [expat.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_f6690b77df546973).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67343)

  **Call shape [`XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67343):**

  ```lm2
  document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2119)

  Source: [expat.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dee98d1c89ec874d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67354)

  **Call shape [`XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67354):**

  ```lm2
  document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2158)

  Source: [expat.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_a6c38536e31815c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67365)

  **Call shape [`XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67365):**

  ```lm2
  document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2076)

  Source: [expat.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0d0ec409060bdff5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67376)

  **Call shape [`XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67376):**

  ```lm2
  document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2194)

  Source: [expat.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_484ddf04e0aaf05d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67387)

  **Call shape [`XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67387):**

  ```lm2
  document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2253)

  Source: [expat.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_965075ee6f9785fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67398)

  **Call shape [`XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67398):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2208)

  Source: [expat.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b25eff3919e44acf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67778)

  **Call shape [`XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67778):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2215)

  Source: [expat.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1c22ae0285a72254).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e3adcb4782dc1a7e)

  DEPRECATED since Expat 2.8.0.

  **Call form `XML_SetHashSalt`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2311)

  Source: [xmlparse.c:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2309) · [expat.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L934)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e3adcb4782dc1a7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67617)

  **Call shape [`XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67617):**

  ```lm2
  document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2316)

  Source: [expat.h:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b6cc821d0286eb16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538)

  **Call shape [`XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538):**

  ```lm2
  document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2177)

  Source: [expat.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b250b4e07ab4975a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67409)

  **Call shape [`XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67409):**

  ```lm2
  document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2201)

  Source: [expat.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_efdc3dc869b1a84d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67420)

  **Call shape [`XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67420):**

  ```lm2
  document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2171)

  Source: [expat.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ce7de13d8d9cda3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67629)

  **Call shape [`XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67629):**

  ```lm2
  document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2265)

  Source: [expat.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L921)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_62c9b326f1331e78).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67431)

  **Call shape [`XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67431):**

  ```lm2
  document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2089)

  Source: [expat.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_eabd178e02e3e11f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67643)

  **Call shape [`XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67643):**

  ```lm2
  document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3447)

  Source: [expat.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1116)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_f7993c84d3164ab8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67657)

  **Call shape [`XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67657):**

  ```lm2
  document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3470)

  Source: [expat.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1119)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_47372c1b3b48b66b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67713)

  **Call shape [`XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67713):**

  ```lm2
  document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3499)

  Source: [expat.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1122)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b64ff9a5959b8413).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67742)

  **Call shape [`XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67742):**

  ```lm2
  document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2006)

  Source: [expat.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1eeb86dc0a90d0ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67442)

  **Call shape [`XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67442):**

  ```lm2
  document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2225)

  Source: [expat.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ffeabc04a4a77d5b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67453)

  **Call shape [`XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67453):**

  ```lm2
  document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2112)

  Source: [expat.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_08500afb4606471b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67477)

  **Call shape [`XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67477):**

  ```lm2
  document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2151)

  Source: [expat.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_854408799efbcc16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67501)

  **Call shape [`XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67501):**

  ```lm2
  document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2070)

  Source: [expat.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_28d1d33903a48ba3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525)

  **Call shape [`XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525):**

  ```lm2
  document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2187)

  Source: [expat.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_a8d752857e97365f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67551)

  **Call shape [`XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67551):**

  ```lm2
  document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2232)

  Source: [expat.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L676)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ffa691af2a3a42cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67798)

  **Upstream usage excerpt:**

  ```c
  if (! parser) {
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }

  XML_SetUserData(parser, &depth);
  XML_SetElementHandler(parser, startElement, endElement);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67798):**

  ```lm2
  document\markup\expat\XML_SetUserData(input_parser input_userData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2016)

  Source: [expat.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L706) · [elements.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_80fe0daacd35fea2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573)

  **Call shape [`XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573):**

  ```lm2
  document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2259)

  Source: [expat.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ef0ebe7d44df20aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67282)

  **Call shape [`XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67282):**

  ```lm2
  document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1990)

  Source: [expat.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L747)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b343026eaf45adf0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

### Positions, errors and parse state

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `code`, `status` | An error code to describe as text, or storage for the current XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67197)

  **Upstream usage excerpt:**

  ```c
    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);

  XML_ParserFree(parser);
  return 0;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67197):**

  ```lm2
  document\markup\expat\XML_ErrorString(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3134)

  Source: [expat.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1035) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_47aa5b7890ac2eb4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L67977)

  **Call shape [`XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L67977):**

  ```lm2
  document\markup\expat\XML_ExpatVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlparse.c:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3242)

  Source: [expat.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1039)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_580f9c57f65d092f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L67961)

  **Call shape [`XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L67961):**

  ```lm2
  document\markup\expat\XML_ExpatVersionInfo()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlparse.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3261)

  Source: [expat.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1051)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0206c199f66d1c0f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3c8b73831a16ce0a)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentByteCount`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2971)

  Source: [xmlparse.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2969) · [expat.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L987)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3c8b73831a16ce0a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67009)

  **Call shape [`XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67009):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteCount64(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2960)

  Source: [expat.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L989)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_fa19884b4c447a37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e5126f02e2cb4ea)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentByteIndex`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:2950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2950)

  Source: [xmlparse.c:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2948) · [expat.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L979)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e5126f02e2cb4ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L66991)

  **Call shape [`XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L66991):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2938)

  Source: [expat.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L980)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dd08d162f8255bfd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8f61b7318e3fdeca)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentColumnNumber`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3068)

  Source: [xmlparse.c:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3066) · [expat.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L976)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8f61b7318e3fdeca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67014)

  **Call shape [`XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67014):**

  ```lm2
  document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3055)

  Source: [expat.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_c03f745c58a8484e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1ad544854b5b006b)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentLineNumber`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3045)

  Source: [xmlparse.c:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3043) · [expat.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1ad544854b5b006b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67019)

  **Upstream usage excerpt:**

  ```c

    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);

  XML_ParserFree(parser);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67019):**

  ```lm2
  document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3032)

  Source: [expat.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L974) · [elements.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_34b7ef32abb4b031).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L66959)

  **Upstream usage excerpt:**

  ```c
    done = feof(stdin) ? XML_TRUE : XML_FALSE;

    if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
      fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
              XML_GetCurrentLineNumber64(parser),
              XML_ErrorString(XML_GetErrorCode(parser)));
      XML_ParserFree(parser);
      return 1;
    }
  } while (! done);

  XML_ParserFree(parser);
  return 0;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L66959):**

  ```lm2
  document\markup\expat\XML_GetErrorCode(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2931)

  Source: [expat.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L950) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_73a8f7b613882994).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67820)

  **Call shape [`XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67820):**

  ```lm2
  document\markup\expat\XML_GetParsingStatus(input_parser input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2923)

  Source: [expat.h:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L868)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e4b7490eea144f01).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

<a id="example-capi_34b7ef32abb4b031"></a>
#### Call template: `document\markup\XML_GetCurrentLineNumber64`

Parse a three-line XML document and read the final one-based line number.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        document\markup\expat\XML_Parser: parser
        return: uint64_t
        run:
            return: document\markup\XML_GetCurrentLineNumber64(parser)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `parser` | A live XML_Parser after a successful complete XML_Parse of <root>, newline, <item/>, newline, </root>, with no trailing newline. |

Conditions of this example:

- Check parsing succeeded and keep the parser live. Use the retained XML_GetCurrentLineNumber64 API; the older accessor can truncate on some platforms.
- The fixture owns the parser and frees it with XML_ParserFree after the query. Any callbacks complete during the parse.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L61)

Test execution status: `NOT_RUN`.

### Parser buffers and data

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `size`, `len` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Memory/content model allocated by the parser, or a queried property. Offset receives the current input-context position. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67809)

  **Upstream usage excerpt:**

  ```c
  static void XMLCALL
  handleElementDeclaration(void *userData, const XML_Char *name,
                           XML_Content *model) {
    XML_Parser parser = userData;
    const bool success = dumpContentModel(name, model);
    XML_FreeContentModel(parser, model);
    if (! success) {
      XML_StopParser(parser, /* resumable= */ XML_FALSE);
    }
  }

  int
  main(void) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67809):**

  ```lm2
  document\markup\expat\XML_FreeContentModel(input_parser input_model)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3078)

  Source: [expat.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1014) · [element_declarations.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_87474315b2bf15c3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67000)

  **Call shape [`XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67000):**

  ```lm2
  document\markup\expat\XML_GetBase(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2040)

  Source: [expat.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_373d980f444c88ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67753)

  **Upstream usage excerpt:**

  ```c

  XML_SetUserData(parser, &depth);
  XML_SetElementHandler(parser, startElement, endElement);

  do {
    void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
    if (! buf) {
      fprintf(stderr, "Couldn't allocate memory for buffer\n");
      XML_ParserFree(parser);
      return 1;
    }

    const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files. Execution: NOT_RUN. Source prerequisites: XML в stdin.

  **Call shape [`XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67753):**

  ```lm2
  document\markup\expat\XML_GetBuffer(input_parser input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2725)

  Source: [expat.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L793) · [elements.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bb3ecd4e78be4eec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67894)

  **Call shape [`XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67894):**

  ```lm2
  document\markup\expat\XML_GetBuffer64(input_parser input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2738)

  Source: [expat.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_98c2d91e795620fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L66977)

  **Call shape [`XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L66977):**

  ```lm2
  document\markup\expat\XML_GetIdAttributeIndex(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2054)

  Source: [expat.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_85a480f05b1d394b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bac70aff323f748c)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetInputContext`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3000)

  Source: [xmlparse.c:2998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2998) · [expat.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1003)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bac70aff323f748c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67882)

  **Call shape [`XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67882):**

  ```lm2
  document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2979)

  Source: [expat.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1005)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dd8288bf54fed455).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67671)

  **Call shape [`XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67671):**

  ```lm2
  document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3529)

  Source: [expat.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1107)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_714bed509313ae45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67685)

  **Call shape [`XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67685):**

  ```lm2
  document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3556)

  Source: [expat.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_10a19c4c3251c35f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67699)

  **Call shape [`XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67699):**

  ```lm2
  document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3585)

  Source: [expat.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_165a7bd9809470a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L66982)

  **Call shape [`XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L66982):**

  ```lm2
  document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2047)

  Source: [expat.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7ecae66ef4559ba7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67788)

  **Call shape [`XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67788):**

  ```lm2
  document\markup\expat\XML_MemFree(input_parser input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlparse.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3108)

  Source: [expat.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1027)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7704fc04908fea29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_d7a9b4b51bc49ae8)

  **Call form `XML_MemMalloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [xmlparse.c:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3088)

  Source: [expat.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1020)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_d7a9b4b51bc49ae8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7bd378b9cde779d8)

  **Call form `XML_MemRealloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [xmlparse.c:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3098)

  Source: [expat.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1024)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7bd378b9cde779d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

### Text, names and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `x` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68232)

  returns the value of the requested tag attribute, or NULL if not found

  **Call shape [`ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68232):**

  ```lm2
  document\markup\ezxml\ezxml_attr(input_xml input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-76)

  Source: [ezxml.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L75) · [ezxml.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_d40db43917262b03).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68178)

  removes a tag along with its subtags without freeing its memory

  **Call shape [`ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68178):**

  ```lm2
  document\markup\ezxml\ezxml_cut(input_xml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-966)

  Source: [ezxml.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L965) · [ezxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_23e3cb58bf89e52b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68188)

  returns parser error message or empty string if none

  **Call shape [`ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68188):**

  ```lm2
  document\markup\ezxml\ezxml_error(input_xml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-827)

  Source: [ezxml.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L826) · [ezxml.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_faee904cba24c597).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68207)

  frees the memory allocated for an ezxml structure

  **Call shape [`ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68207):**

  ```lm2
  document\markup\ezxml\ezxml_free(input_xml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-784)

  Source: [ezxml.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L783) · [ezxml.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_29727c81456c35c2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e15635c914c8e95e)

  Traverses the ezxml sturcture to retrieve a specific subtag. Takes a variable length list of tag names and indexes. The argument list must be terminated by either an index of -1 or an empty string tag name. Example: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); This retrieves the title of the 3rd book on the 1st shelf of library. Returns NULL if not found.

  **Call form `ezxml_get`:** variadic arguments require a finite typed specialization

  **C implementation:** [ezxml.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-111)

  Source: [ezxml.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L96) · [ezxml.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e15635c914c8e95e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68329)

  Returns the Nth tag with the same name in the same section at the same depth or NULL if not found. An index of 0 returns the tag given.

  **Call shape [`ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68329):**

  ```lm2
  document\markup\ezxml\ezxml_idx(input_xml input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-69)

  Source: [ezxml.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L67) · [ezxml.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e808c9fb7010b0a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68315)

  inserts an existing tag into an ezxml structure

  **Call shape [`ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68315):**

  ```lm2
  document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-849)

  Source: [ezxml.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L848) · [ezxml.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_6f2046823b043242).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68157)

  returns a new empty ezxml structure with the given root tag name

  **Call shape [`ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68157):**

  ```lm2
  document\markup\ezxml\ezxml_new(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-834)

  Source: [ezxml.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L833) · [ezxml.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_9bc2d779acaa09fb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68256)

  returns a NULL terminated array of processing instructions for the given target

  **Call shape [`ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68256):**

  ```lm2
  document\markup\ezxml\ezxml_pi(input_xml input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-124)

  Source: [ezxml.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L122) · [ezxml.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_98090be0e798bf9f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68284)

  Sets the given tag attribute or adds a new attribute if not found. A value of NULL will remove the specified attribute. Returns the tag given.

  **Call shape [`ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68284):**

  ```lm2
  document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-918)

  Source: [ezxml.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L916) · [ezxml.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_de5b4a1fa60dd301).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68342)

  sets a flag for the given tag and returns the tag

  **Call shape [`ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68342):**

  ```lm2
  document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-959)

  Source: [ezxml.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L958) · [ezxml.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_bbe2b58e6c125af7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68268)

  sets the character content for the given tag and returns the tag

  **Call shape [`ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68268):**

  ```lm2
  document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-907)

  Source: [ezxml.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L906) · [ezxml.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_d1e703225cac16c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68198)

  Converts an ezxml structure back to xml. Returns a string of xml data that must be freed.

  **Call shape [`ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68198):**

  ```lm2
  document\markup\ezxml\ezxml_toxml(input_xml)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ezxml.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-745)

  Source: [ezxml.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L743) · [ezxml.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_3f78ca0b18a71760).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\md_html`](../../docs/core_catalog/bindings/document.lm2#L68719)

  Render Markdown into HTML.

  **Upstream usage excerpt:**

  ```c

  /* Parse the document. This shall call our callbacks provided via the
   * md_renderer_t structure. */
  t0 = clock();

  ret = md_html(buf_in.data, (MD_SIZE)buf_in.size, process_output,
              (void*) &buf_out, p_flags, r_flags);

  t1 = clock();
  if(ret != 0) {
      fprintf(stderr, "Parsing failed.\n");
      goto out;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Markdown из stdin или указанного файла.

  **Call shape [`md_html`](../../docs/core_catalog/bindings/document.lm2#L68719):**

  ```lm2
  document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md4c-html.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=en#line-618)

  Source: [md4c-html.h:43](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L43) · [md4c-html.h:59](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_md4c.md#method-capi_cc00007eea7cd145).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown) · [Repository: md4c: md_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)

- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68797)

  May be called after the last character has been given to yxml_parse(). Returns YXML_OK if the XML document is valid, YXML_EEOF otherwise. Using this function isn't really necessary, but can be used to detect documents that don't end correctly. In particular, an error is returned when the XML document did not contain a (complete) root element, or when the document ended while in a comment or processing instruction.

  **Call shape [`yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68797):**

  ```lm2
  document\markup\yxml\yxml_eof(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [yxml.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-1053)

  Source: [yxml.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L137) · [yxml.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_23a6863cfadd7c26).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68783)

  **Call shape [`yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68783):**

  ```lm2
  document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [yxml.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-324)

  Source: [yxml.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L131) · [yxml.c:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_9ebfdf3b6695c6fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68758)

  Returns the length of the element name (x->elem), attribute name (x->attr), or PI name (x->pi). This function should ONLY be used directly after the YXML_ELEMSTART, YXML_ATTRSTART or YXML_PISTART (respectively) tokens have been returned by yxml_parse(), calling this at any other time may not give the correct results. This function should also NOT be used on strings other than x->elem, x->attr or x->pi.

  **Call shape [`yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68758):**

  ```lm2
  document\markup\yxml\yxml_symlen(input_x input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [yxml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-156)

  Source: [yxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L150) · [yxml.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_0a12629201f8dfec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

<a id="example-capi_d40db43917262b03"></a>
#### Call template: `document\markup\ezxml_attr`

Look up a missing id attribute on a root element with no attributes or DTD defaults.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        document\markup\ezxml\ezxml_t: xml
        const_char_ptr: attr
        return: const_char_ptr
        run:
            return: document\markup\ezxml_attr(xml attr)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `xml` | A live ezxml root parsed from the exact writable XML buffer <root/>; keep the backing buffer and root alive. |
| `attr` | `"id"` — The absent attribute name. |

The check expects the native result: `NULL`.

[LMX example](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L65)

Test execution status: `NOT_RUN`.

<a id="example-capi_0a12629201f8dfec"></a>
#### Call template: `document\markup\yxml_symlen`

Measure the root element name immediately after parsing <root>.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\markup\yxml\yxml_t: x
        const_char_ptr: s
        return: size_t
        run:
            return: document\markup\yxml_symlen(x s)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `x` | Live yxml_t initialized with a stack large enough for the document and stopped immediately after YXML_ELEMSTART for <root>. |
| `s` | Exactly x->elem from that parser event, not a separately allocated copy of the name. |

Conditions of this example:

- Do not advance or destroy the parser before measuring this borrowed symbol.

The check expects the native result: `4`.

[LMX example](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L65)

Test execution status: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Extensions, options and resources

Gumbo distinguishes original tag spelling from normalized names. String slices reference source bytes; release parse output using the options with which it was created.

| Arguments | Meaning and use |
| --- | --- |
| `options`, `output` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | A Gumbo tag/attribute name or string range. A vector contains parsed-tree elements; element identifies the item to find. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68574)

  Release the memory used for the parse tree & parse errors.

  **Upstream usage excerpt:**

  ```c
    read_file(fp, &input, &input_length);
    GumboOutput* output = gumbo_parse_with_options(
        &kGumboDefaultOptions, input, input_length);
    const char* title = find_title(output->root);
    printf("%s\n", title);
    gumbo_destroy_output(&kGumboDefaultOptions, output);
    free(input);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: HTML-файл пользователя.

  **Call shape [`gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68574):**

  ```lm2
  document\markup\gumbo\gumbo_destroy_output(input_options input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4177)

  Source: [gumbo.h:664](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L664) · [gumbo.h:665](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_be734616003b04fd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_destroy_output](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665)

- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68588)

  Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists. This uses a case-insensitive match, as HTML is case-insensitive.

  **Call shape [`gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68588):**

  ```lm2
  document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fattribute.c&lang=en#line-28)

  Source: [gumbo.h:280](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L280) · [gumbo.h:285](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_ae6679635bb5e163).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_get_attribute](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)

- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68634)

  Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer. Instead, we provide this helper function that clients can use to rename SVG tags as appropriate. Returns the case-normalized SVG tagname if a replacement is found, or NULL if no normalization is called for. The return value is static data and owned by the library.

  **Call shape [`gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68634):**

  ```lm2
  document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-1671)

  Source: [gumbo.h:186](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L186) · [gumbo.h:198](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_dd70a688154d68a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_normalize_svg_tagname](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)

- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68458)

  Returns the normalized (usually all-lowercased, except for foreign content) tag name for an GumboTag enum. Return value is static data owned by the library.

  **Call shape [`gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68458):**

  ```lm2
  document\markup\gumbo\gumbo_normalized_tagname(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tag.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-35)

  Source: [gumbo.h:167](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L167) · [gumbo.h:172](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_0e1e4b31c44256f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_normalized_tagname](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)

- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68614)

  Compares two GumboStringPieces, and returns true if they're equal or false otherwise.

  **Call shape [`gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68614):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string_piece.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=en#line-30)

  Source: [gumbo.h:99](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L99) · [gumbo.h:103](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_cafcbfab56552dae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_string_equals](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)

- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68621)

  Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.

  **Call shape [`gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68621):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string_piece.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=en#line-36)

  Source: [gumbo.h:106](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L106) · [gumbo.h:110](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_b28737df7f011191).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_string_equals_ignore_case](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)

- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68521)

  Converts a tag name string (which may be in upper or mixed case) to a tag enum. The `tag` version expects `tagname` to be NULL-terminated

  **Call shape [`gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68521):**

  ```lm2
  document\markup\gumbo\gumbo_tag_enum(input_tagname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tag.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-93)

  Source: [gumbo.h:200](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L200) · [gumbo.h:204](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_1e16ec3fea535930).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_tag_enum](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)

- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68601)

  Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately. The tag name is in the original case and shares a buffer with the original text, to simplify memory management. Behavior is undefined if a string-piece that doesn't represent an HTML tag (<tagname> or </tagname>) is passed in. If the string piece is completely empty (NULL data pointer), then this function will exit successfully as a no-op.

  **Call shape [`gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68601):**

  ```lm2
  document\markup\gumbo\gumbo_tag_from_original_text(input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tag.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-40)

  Source: [gumbo.h:174](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L174) · [gumbo.h:184](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_7888b70b8f37675f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_tag_from_original_text](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)

- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68533)

  **Call shape [`gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68533):**

  ```lm2
  document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tag.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-80)

  Source: [gumbo.h:205](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_b63b50c074d02711).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_tagn_enum](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68547)

  Returns the first index at which an element appears in this vector (testing by pointer equality), or -1 if it never does.

  **Call shape [`gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68547):**

  ```lm2
  document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fvector.c&lang=en#line-85)

  Source: [gumbo.h:138](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L138) · [gumbo.h:142](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_2671948aec07e0bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_vector_index_of](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)

<a id="example-capi_cafcbfab56552dae"></a>
### Call template: `document\markup\gumbo_string_equals`

Compare two separately owned three-byte slices containing abc.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\markup\gumbo\const_GumboStringPiece: str1
        @document\markup\gumbo\const_GumboStringPiece: str2
        return: native_bool
        run:
            return: document\markup\gumbo_string_equals(str1 str2)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `str1` | A GumboStringPiece with length 3 and readable bytes abc. |
| `str2` | A second GumboStringPiece with length 3 and readable bytes abc at a different allocation. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L64)

Test execution status: `NOT_RUN`.
