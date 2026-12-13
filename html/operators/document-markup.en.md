# Document markup

Document markup — the Expat, ezXML, Gumbo, MD4C and yxml libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\markup`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ezXML | [Help](../../docs/core_catalog/bindings/documents_ezxml.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_ezxml.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68201) | Parse XML into trees with borrowed attribute/text strings. |
| Gumbo | [Help](../../docs/core_catalog/bindings/documents_gumbo.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_gumbo.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68471) | HTML5 document parsing and bounded string/vector helpers. |
| MD4C | [Help](../../docs/core_catalog/bindings/documents_md4c.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_md4c.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68706) | Markdown parsing through synchronous block, span and text callbacks. |
| yxml | [Help](../../docs/core_catalog/bindings/documents_yxml.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_yxml.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L68793) | Parse XML one byte at a time with caller-owned parser and stack storage. |
| Expat | [Help](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2) · [Example](../../docs/core_catalog/bindings/help/xlsxio_expat.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66826) | Streaming XML parsing with handlers for elements with attributes and character data. |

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

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67924)

  **Call shape [`XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L67924):**

  ```lm2
  document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
  ```

  **C implementation:** [xmlparse.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1719)

  Source: [expat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-887) · [LMX adapter: document.lm2:67913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67913)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_c0746902cd2ae0dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67639)

  **Call shape [`XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L67639):**

  ```lm2
  document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
  ```

  **C implementation:** [xmlparse.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2346)

  Source: [expat.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-786) · [LMX adapter: document.lm2:67628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67628)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_05824a9ffe42e3ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

  <a id="scenario-more_data_expat_events"></a>
  **Read XML through Expat events**

  Feed an XML document in two chunks. Callbacks count open elements and collect text while preserving their state between XML_Parse calls.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/xlsxio_expat.lm2"

  ExpatEvents:
      return: int
      run:
          document\markup\expat\XML_Parser: parser := document\markup\XML_ParserCreate(0)
          ExpatNative\Events: events
          Standard\memset(@events, 0, sizeof(events))
          Standard\assert(parser != 0)
          document\markup\XML_SetUserData(parser, @events)
          document\markup\XML_SetElementHandler(parser, ExpatNative\startCallback(), ExpatNative\endCallback())
          document\markup\XML_SetCharacterDataHandler(parser, ExpatNative\textCallback())
          Standard\assert(document\markup\XML_Parse(parser, "<root><value>4", 14, ExpatNative\XML_FALSE()) = ExpatNative\XML_STATUS_OK())
          Standard\assert(document\markup\XML_Parse(parser, "2</value></root>", 16, ExpatNative\XML_TRUE()) = ExpatNative\XML_STATUS_OK())
          Standard\assert(events\starts = 2 && events\depth = 0 && Standard\strcmp(@events\text[0], "42") = 0)
          document\markup\XML_ParserFree(parser)
          Standard\puts("Expat: 2 elements, text 42")
          return: 0
  ```

  After the final chunk, two elements have been read, depth returns to zero and text equals 42. The final-chunk flag makes the parser verify that the XML is complete.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.lm3&lang=en&ref=main#line-1)

- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67655)

  **Call shape [`XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L67655):**

  ```lm2
  document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
  ```

  **C implementation:** [xmlparse.c:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2357)

  Source: [expat.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-790) · [LMX adapter: document.lm2:67644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67644)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_5e8706ef1c7c4a01).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67819)

  **Call shape [`XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L67819):**

  ```lm2
  document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
  ```

  **C implementation:** [xmlparse.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2606)

  Source: [expat.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-800) · [LMX adapter: document.lm2:67810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67810)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0b4f821583baddb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67964)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67964):**

  ```lm2
  document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
  ```

  **C implementation:** [xmlparse.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2619)

  Source: [expat.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-804) · [LMX adapter: document.lm2:67955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67955) · [elements.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_49d7a904d935c5d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L68050)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L68050):**

  ```lm2
  document\markup\expat\XML_ParserCreate(input_encoding)
  ```

  **C implementation:** [xmlparse.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1083)

  Source: [expat.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-262) · [LMX adapter: document.lm2:68044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68044) · [elements.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-77)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_4ee9f74c4d42665e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67998)

  **Call shape [`XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L67998):**

  ```lm2
  document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
  ```

  **C implementation:** [xmlparse.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1088)

  Source: [expat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-287) · [LMX adapter: document.lm2:67989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67989)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_86661bd30cfac284).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L68014)

  **Call shape [`XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L68014):**

  ```lm2
  document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
  ```

  **C implementation:** [xmlparse.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1313)

  Source: [expat.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-299) · [LMX adapter: document.lm2:68003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68003)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_62bc54b9f78c93c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67117)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L67117):**

  ```lm2
  document\markup\expat\XML_ParserFree(input_parser)
  ```

  **C implementation:** [xmlparse.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1904)

  Source: [expat.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1031) · [LMX adapter: document.lm2:67108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67108) · [elements.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-93)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_f0c0f3421de2450d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67896)

  **Call shape [`XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L67896):**

  ```lm2
  document\markup\expat\XML_ParserReset(input_parser input_encoding)
  ```

  **C implementation:** [xmlparse.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1626)

  Source: [expat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-313) · [LMX adapter: document.lm2:67888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67888)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_4d8855cb3ef63ed4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L67053)

  **Call shape [`XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L67053):**

  ```lm2
  document\markup\expat\XML_ResumeParser(input_parser)
  ```

  **C implementation:** [xmlparse.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2881)

  Source: [expat.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-853) · [LMX adapter: document.lm2:67048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67048)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_fb0a37ff6a66a134).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67306)

  **Call shape [`XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L67306):**

  ```lm2
  document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
  ```

  **C implementation:** [xmlparse.c:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3440)

  Source: [expat.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1151) · [LMX adapter: document.lm2:67298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67298)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8bf773e1af9d9c4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67611)

  **Call shape [`XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67611):**

  ```lm2
  document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2164)

  Source: [expat.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-637) · [LMX adapter: document.lm2:67605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67605)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_5ea75af69220e706).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67317)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L67317):**

  ```lm2
  document\markup\expat\XML_StopParser(input_parser input_resumable)
  ```

  **C implementation:** [xmlparse.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2845)

  Source: [expat.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-838) · [LMX adapter: document.lm2:67310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67310) · [element_declarations.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0295af201fc02376).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67122)

  **Call shape [`XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67122):**

  ```lm2
  document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
  ```

  **C implementation:** [xmlparse.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1984)

  Source: [expat.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-725) · [LMX adapter: document.lm2:67108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67108)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e8720628062353ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68282)

  A wrapper for ezxml_parse_str() that accepts a file descriptor. First attempts to mem map the file. Failing that, reads the file into memory. Returns NULL on failure.

  **Call shape [`ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L68282):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fd(input_fd)
  ```

  **C implementation:** [ezxml.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-626)

  Source: [ezxml.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-623) · [ezxml.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-62) · [LMX adapter: document.lm2:68275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68275)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e05c0ef009c8dde9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68210)

  a wrapper for ezxml_parse_fd() that accepts a file name

  **Call shape [`ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L68210):**

  ```lm2
  document\markup\ezxml\ezxml_parse_file(input_file)
  ```

  <a id="worked-capi_465a455d60beba97"></a>
  **LMX example · `ezxml_parse_file`**

  Collect the inputs of `ezxml_parse_file` in one method description.

  ```lm2
  ReadEzxmlParseFile:
      const: @char: file
      return: document\markup\ezxml\ezxml_t
      run:
          return: document\markup\ezxml\ezxml_parse_file(file)
  ```

  Calling `run` yields a `ezxml_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  a wrapper for ezxml_parse_fd that accepts a file name

  </details>

  **C implementation:** [ezxml.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-656)

  Source: [ezxml.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-655) · [ezxml.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-67) · [LMX adapter: document.lm2:68204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68204)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_465a455d60beba97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68432)

  Wrapper for ezxml_parse_str() that accepts a file stream. Reads the entire stream into memory and then parses it. For xml files, use ezxml_parse_file() or ezxml_parse_fd()

  **Call shape [`ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L68432):**

  ```lm2
  document\markup\ezxml\ezxml_parse_fp(input_fp)
  ```

  **C implementation:** [ezxml.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-605)

  Source: [ezxml.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-602) · [ezxml.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-70) · [LMX adapter: document.lm2:68425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68425)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_1db9d26b8a0fa878).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68420)

  Given a string of xml data and its length, parses it and creates an ezxml structure. For efficiency, modifies the data by adding null terminators and decoding ampersand sequences. If you don't want this, copy the data and pass in the copy. Returns NULL on failure.

  **Call shape [`ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L68420):**

  ```lm2
  document\markup\ezxml\ezxml_parse_str(input_s input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  parse the given xml string and return an ezxml structure

  </details>

  **C implementation:** [ezxml.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-470)

  Source: [ezxml.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-469) · [ezxml.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-56) · [LMX adapter: document.lm2:68410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68410)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_fda3a8e750816438).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68553)

  Parses a buffer of UTF8 text into an GumboNode parse tree. The buffer must live at least as long as the parse tree, as some fields (eg. original_text) point directly into the original buffer.

  **Call shape [`gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L68553):**

  ```lm2
  document\markup\gumbo\gumbo_parse(input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This doesn't support buffers longer than 4 gigabytes.

  </details>

  **C implementation:** [parser.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4066)

  Source: [gumbo.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-648) · [LMX adapter: document.lm2:68546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68546) · [gumbo.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-655) · [LMX adapter: document.lm2:68546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68546)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_c9ebbb232ddc24bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:655 (gumbo: gumbo_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-655) · [LMX adapter: document.lm2:68546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68546)

  <a id="scenario-more_data_gumbo_html"></a>
  **Read an attribute from a repaired HTML tree**

  Parse HTML without explicit html or body elements. Gumbo inserts those elements according to HTML rules and exposes the resulting tree’s attributes.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_gumbo.lm2"

  GumboHtml:
      return: int
      run:
          @document\markup\gumbo\GumboOutput: output := document\markup\gumbo_parse("<p id='notice'>A&amp;B</p>")
          Standard\assert(output != 0 && output\root\v\element\tag = GumboNative\GUMBO_TAG_HTML())
          @GumboNative\Node: body := (cast: (@GumboNative\Node) output\root\v\element\children\data[1])
          @GumboNative\Node: paragraph := (cast: (@GumboNative\Node) body\v\element\children\data[0])
          @GumboNative\Node: text := (cast: (@GumboNative\Node) paragraph\v\element\children\data[0])
          Standard\assert(body\v\element\tag = GumboNative\GUMBO_TAG_BODY() && paragraph\v\element\tag = GumboNative\GUMBO_TAG_P())
          @document\markup\gumbo\GumboAttribute: id := document\markup\gumbo_get_attribute(@paragraph\v\element\attributes, "id")
          Standard\assert(id != 0 && Standard\strcmp(id\value, "notice") = 0)
          Standard\assert(text\type = GumboNative\GUMBO_NODE_TEXT() && Standard\strcmp(text\v\text\text, "A&B") = 0)
          document\markup\gumbo_destroy_output(GumboNative\defaultOptions(), output)
          Standard\puts("paragraph notice: A&B")
          return: 0
  ```

  Find the paragraph and check id=notice and the text A&B after expanding &amp;. Release the output tree and all strings it owns together.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.lm3&lang=en&ref=main#line-1)

- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68606)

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

  Supply an HTML file. Example license — Apache-2.0.

  **Call shape [`gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L68606):**

  ```lm2
  document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
  ```

  **C implementation:** [parser.c:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4071)

  Source: [gumbo.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-657) · [LMX adapter: document.lm2:68595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68595) · [gumbo.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-661) · [LMX adapter: document.lm2:68595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68595)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_53d532c4109be566).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:661 (gumbo: gumbo_parse_with_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-661) · [LMX adapter: document.lm2:68595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68595)

- [`document\markup\md_parse`](../../docs/core_catalog/bindings/document.lm2#L68786)

  Parse the Markdown document stored in the string 'text' of size 'size'. The parser provides callbacks to be called during the parsing so the caller can render the document on the screen or convert the Markdown to another format.

  **Call shape [`md_parse`](../../docs/core_catalog/bindings/document.lm2#L68786):**

  ```lm2
  document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Zero is returned on success. If a runtime error occurs (e.g. a memory
  fails), -1 is returned. If the processing is aborted due any callback
  returning non-zero, the return value of the callback is returned.

  *****************
  **  Public API  ***
  ******************

  </details>

  **C implementation:** [md4c.c:7339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=en#line-7339)

  Source: [md4c.c:7334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=en#line-7334) · [md4c.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-479) · [LMX adapter: document.lm2:68771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68771)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_md4c.md#method-capi_30bf1b1fd3228f1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown) · [C source: md4c.h:488 (md4c: md_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-488) · [LMX adapter: document.lm2:68771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68771)

- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68819)

  **Call shape [`yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L68819):**

  ```lm2
  document\markup\yxml\yxml_parse(input_arg1 input_arg2)
  ```

  **C implementation:** [yxml.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-335)

  Source: [yxml.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-134) · [LMX adapter: document.lm2:68811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68811) · [yxml.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-335)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_97192bcdb93d77e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

  <a id="scenario-data_yxml_stream"></a>
  **Read XML events one byte at a time**

  Feed XML one byte at a time and count opening and closing events. Check completion after the last byte, then reuse the parser to detect a mismatched closing tag.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/yxml.lm2"

  YxmlStream:
      return: int
      run:
          []char: inputBytes := "<shelf><book/><book/></shelf>\0"
          const: @char: input := @inputBytes[0]
          []char: invalidBytes := "<a></b>\0"
          const: @char: invalid := @invalidBytes[0]
          @char: stack := Standard\malloc(512)
          document\markup\yxml\yxml_t: parser
          document\markup\yxml\yxml_ret_t: event
          int: starts := 0
          int: ends := 0
          int: rejected := 0
          size_t: i := 0
          Standard\assert(stack != 0)
          document\markup\yxml_init(@parser, stack, 512)
          while: input[i] != 0
              event := document\markup\yxml_parse(@parser, input[i])
              Standard\assert(event >= 0)
              if: event = YxmlNative\YXML_ELEMSTART()
                  starts := starts + 1
              if: event = YxmlNative\YXML_ELEMEND()
                  ends := ends + 1
              i := i + 1
          Standard\assert(document\markup\yxml_eof(@parser) = YxmlNative\YXML_OK())
          Standard\assert(starts = 3 && ends = 3)
          document\markup\yxml_init(@parser, stack, 512)
          i := 0
          while: invalid[i] != 0
              event := document\markup\yxml_parse(@parser, invalid[i])
              if: event < 0
                  rejected := 1
                  break
              i := i + 1
          Standard\assert(rejected)
          Standard\free(stack)
          Standard\puts("elements: 3, malformed XML rejected")
          return: 0
  ```

  A shelf with two empty book elements produces three starts and three ends. The input `<a></b>` is rejected; release the parser stack after both parses.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.lm3&lang=en&ref=main#line-1)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### LMX example · `md_parse`

Pass the three bytes `# H` to MD4C. Configure the parser callbacks to collect events in `events` and return 0 to continue.

```lm2
ReadHeading:
    const: @document\markup\md4c\MD_CHAR: markdown
    const: @document\markup\md4c\MD_PARSER: parser
    @: events
    return: int
    run:
        document\markup\md4c\MD_SIZE: length := 3
        return: document\markup\md4c\md_parse(markdown length parser events)
```

Result 0 means success. Five events open the document and heading, deliver H and close the two structures.

[`md_parse`](../../docs/core_catalog/bindings/help/documents_md4c.md#method-capi_30bf1b1fd3228f1f) · [Reference inputs](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L69) · [Call check](../../docs/core_catalog/bindings/documents_md4c.help.lm2#L109)

**Practical examples**

- [Convert Markdown to HTML](../../docs/core_catalog/bindings/help/documents_md4c.md#scenario-more_data_md4c_html)

<a id="purpose-nodes"></a>
## Nodes and traversal

An ezXML tree supports finding or adding child elements. Expat reports attribute declarations to a handler and exposes parser-feature descriptions.

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `name`, `off` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L68031)

  **Call shape [`XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L68031):**

  ```lm2
  document\markup\expat\XML_GetFeatureList()
  ```

  **C implementation:** [xmlparse.c:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3272)

  Source: [expat.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1088) · [LMX adapter: document.lm2:68026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68026)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_11b025eec4a97283).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67293)

  **Call shape [`XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67293):**

  ```lm2
  document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
  ```

  **C implementation:** [xmlparse.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2247)

  Source: [expat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-234) · [LMX adapter: document.lm2:67287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67287)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e8787e17092ed803).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68363)

  Adds a child tag. off is the offset of the child tag relative to the start of the parent tag's character content. Returns the child tag.

  **Call shape [`ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L68363):**

  ```lm2
  document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
  ```

  **C implementation:** [ezxml.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-892)

  Source: [ezxml.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-890) · [ezxml.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-124) · [LMX adapter: document.lm2:68352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68352)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_5e5993d402406093).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

  <a id="scenario-data_ezxml_roundtrip"></a>
  **Build an XML tree and preserve its text**

  Create a note element with an attribute and a title child. Serialization escapes the text ampersand as `&amp;`; parsing and writing it again should preserve the document.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  EzxmlRoundtrip:
      return: int
      run:
          []char: rootName := "note\0"
          []char: idKey := "id\0"
          []char: idValue := "7\0"
          []char: titleName := "title\0"
          []char: titleText := "A & B\0"
          []char: expectedBytes := "<note id=\"7\"><title>A &amp; B</title></note>\0"
          const: @char: expected := @expectedBytes[0]
          document\markup\ezxml\ezxml_t: root := document\markup\ezxml_new(@rootName[0])
          Standard\assert(root != 0)
          Standard\assert(document\markup\ezxml_set_attr(root, @idKey[0], @idValue[0]) = root)
          document\markup\ezxml\ezxml_t: title := document\markup\ezxml_add_child(root, @titleName[0], 0)
          Standard\assert(title != 0)
          Standard\assert(document\markup\ezxml_set_txt(title, @titleText[0]) = title)
          @char: encoded := document\markup\ezxml_toxml(root)
          Standard\assert(encoded != 0 && Standard\strcmp(encoded, expected) = 0)
          document\markup\ezxml\ezxml_t: restored := document\markup\ezxml_parse_str(encoded, Standard\strlen(encoded))
          Standard\assert(restored != 0)
          const: @char: error := document\markup\ezxml_error(restored)
          Standard\assert(error[0] = 0)
          Standard\assert(Standard\strcmp(document\markup\ezxml_attr(restored, @idKey[0]), "7") = 0)
          @char: again := document\markup\ezxml_toxml(restored)
          Standard\assert(again != 0 && Standard\strcmp(again, expected) = 0)
          Standard\puts(again)
          Standard\free(again)
          document\markup\ezxml_free(restored)
          Standard\free(encoded)
          document\markup\ezxml_free(root)
          return: 0
  ```

  The restored id is 7 and the reserialized document exactly matches the expected XML. Free the buffer parsed in place only after destroying its tree.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.lm3&lang=en&ref=main#line-1)

- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68307)

  returns the first child tag (one level deeper) with the given name or NULL if not found

  **Call shape [`ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L68307):**

  ```lm2
  document\markup\ezxml\ezxml_child(input_xml input_name)
  ```

  <a id="worked-capi_992928b90745f64e"></a>
  **LMX example · `ezxml_child`**

  Collect the inputs of `ezxml_child` in one method description.

  ```lm2
  ReadEzxmlChild:
      document\markup\ezxml\ezxml_t: xml
      const: @char: name
      return: document\markup\ezxml\ezxml_t
      run:
          return: document\markup\ezxml\ezxml_child(xml name)
  ```

  Calling `run` yields a `ezxml_t` value that another method of the same input type can receive.

  **C implementation:** [ezxml.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-60)

  Source: [ezxml.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-75) · [LMX adapter: document.lm2:68299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68299) · [ezxml.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-77) · [LMX adapter: document.lm2:68299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68299)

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

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67112)

  **Call shape [`XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L67112):**

  ```lm2
  document\markup\expat\XML_DefaultCurrent(input_parser)
  ```

  **C implementation:** [xmlparse.c:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3119)

  Source: [expat.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-685) · [LMX adapter: document.lm2:67108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67108)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_5e236de9a4cbdf48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67977)

  **Call shape [`XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67977):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  **C implementation:** [xmlparse.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3417)

  Source: [expat.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1145) · [LMX adapter: document.lm2:67969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67969)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_a767b61602670e98).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67777)

  **Call shape [`XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67777):**

  ```lm2
  document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  **C implementation:** [xmlparse.c:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3393)

  Source: [expat.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1140) · [LMX adapter: document.lm2:67769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67769)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2592bf059f378030).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67884)

  **Call shape [`XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L67884):**

  ```lm2
  document\markup\expat\XML_SetBase(input_parser input_base)
  ```

  **C implementation:** [xmlparse.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2026)

  Source: [expat.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-758) · [LMX adapter: document.lm2:67877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67877)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_aaffce21d516dc3e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67984)

  **Call shape [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L67984):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
  ```

  **C implementation:** [xmlparse.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3365)

  Source: [expat.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1135) · [LMX adapter: document.lm2:67969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67969)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_48901735b112caa2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67783)

  **Call shape [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L67783):**

  ```lm2
  document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
  ```

  **C implementation:** [xmlparse.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3341)

  Source: [expat.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1129) · [LMX adapter: document.lm2:67769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67769)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_40989275a185221d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67514)

  **Call shape [`XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67514):**

  ```lm2
  document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
  ```

  **C implementation:** [xmlparse.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2102)

  Source: [expat.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-599) · [LMX adapter: document.lm2:67506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67506)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_728d60d2550eb950).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67340)

  **Call shape [`XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L67340):**

  ```lm2
  document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2082)

  Source: [expat.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-589) · [LMX adapter: document.lm2:67334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67334)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_c6799fae3f8c5fa1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67351)

  **Call shape [`XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L67351):**

  ```lm2
  document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2096)

  Source: [expat.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-596) · [LMX adapter: document.lm2:67345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67345)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_be0afb9d2301c46f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67362)

  **Call shape [`XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L67362):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2126)

  Source: [expat.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-616) · [LMX adapter: document.lm2:67356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67356)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dd25818782d71bf5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67368)

  **Call shape [`XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L67368):**

  ```lm2
  document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2134)

  Source: [expat.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-623) · [LMX adapter: document.lm2:67356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67356)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1336f1937a8971c3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538)

  **Call shape [`XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67538):**

  ```lm2
  document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
  ```

  **C implementation:** [xmlparse.c:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2142)

  Source: [expat.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-626) · [LMX adapter: document.lm2:67530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67530)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7ebb3ba4a5a246bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67379)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67379):**

  ```lm2
  document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
  ```

  **C implementation:** [xmlparse.c:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2241)

  Source: [expat.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-219) · [LMX adapter: document.lm2:67373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67373) · [element_declarations.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=en#line-200)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3bfa2aea74fd02d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67562)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67562):**

  ```lm2
  document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
  ```

  **C implementation:** [xmlparse.c:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2061)

  Source: [expat.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-579) · [LMX adapter: document.lm2:67554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67554) · [elements.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e2aa41854eb3787).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67908)

  **Call shape [`XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L67908):**

  ```lm2
  document\markup\expat\XML_SetEncoding(input_parser input_encoding)
  ```

  **C implementation:** [xmlparse.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1693)

  Source: [expat.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-718) · [LMX adapter: document.lm2:67900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67900)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_f6690b77df546973).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67390)

  **Call shape [`XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67390):**

  ```lm2
  document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
  ```

  **C implementation:** [xmlparse.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2119)

  Source: [expat.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-608) · [LMX adapter: document.lm2:67384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67384)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dee98d1c89ec874d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67401)

  **Call shape [`XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67401):**

  ```lm2
  document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
  ```

  **C implementation:** [xmlparse.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2158)

  Source: [expat.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-634) · [LMX adapter: document.lm2:67395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67395)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_a6c38536e31815c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67412)

  **Call shape [`XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67412):**

  ```lm2
  document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2076)

  Source: [expat.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-586) · [LMX adapter: document.lm2:67406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67406)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0d0ec409060bdff5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67423)

  **Call shape [`XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67423):**

  ```lm2
  document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
  ```

  **C implementation:** [xmlparse.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2194)

  Source: [expat.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-653) · [LMX adapter: document.lm2:67417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67417)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_484ddf04e0aaf05d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67434)

  **Call shape [`XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67434):**

  ```lm2
  document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2253)

  Source: [expat.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-396) · [LMX adapter: document.lm2:67428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67428)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_965075ee6f9785fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67445)

  **Call shape [`XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L67445):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2208)

  Source: [expat.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-661) · [LMX adapter: document.lm2:67439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67439)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b25eff3919e44acf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67830)

  **Call shape [`XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L67830):**

  ```lm2
  document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
  ```

  **C implementation:** [xmlparse.c:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2215)

  Source: [expat.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-669) · [LMX adapter: document.lm2:67824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67824)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1c22ae0285a72254).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e3adcb4782dc1a7e)

  DEPRECATED since Expat 2.8.0.

  **Call form `XML_SetHashSalt`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2311)

  Source: [xmlparse.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2309) · [expat.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-934) · [LMX description: xlsxio_expat.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e3adcb4782dc1a7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67667)

  **Call shape [`XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L67667):**

  ```lm2
  document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
  ```

  <a id="worked-capi_b6cc821d0286eb16"></a>
  **LMX example · `XML_SetHashSalt16Bytes`**

  Collect the inputs of `XML_SetHashSalt16Bytes` in one method description.

  ```lm2
  ReadXMLSetHashSalt16Bytes:
      document\markup\expat\XML_Parser: parser
      const: @[]uint8_t: entropy
      return: document\markup\expat\XML_Bool
      run:
          return: document\markup\expat\XML_SetHashSalt16Bytes(parser entropy)
  ```

  Calling `run` yields a `XML_Bool` value that another method of the same input type can receive.

  **C implementation:** [xmlparse.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2316)

  Source: [expat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-944) · [LMX adapter: document.lm2:67660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67660)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b6cc821d0286eb16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67586)

  **Call shape [`XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67586):**

  ```lm2
  document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
  ```

  **C implementation:** [xmlparse.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2177)

  Source: [expat.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-644) · [LMX adapter: document.lm2:67578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67578)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b250b4e07ab4975a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67457)

  **Call shape [`XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L67457):**

  ```lm2
  document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2201)

  Source: [expat.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-657) · [LMX adapter: document.lm2:67450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67450)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_efdc3dc869b1a84d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67468)

  **Call shape [`XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67468):**

  ```lm2
  document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2171)

  Source: [expat.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-641) · [LMX adapter: document.lm2:67462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67462)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ce7de13d8d9cda3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67680)

  **Call shape [`XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L67680):**

  ```lm2
  document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
  ```

  **C implementation:** [xmlparse.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2265)

  Source: [expat.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-921) · [LMX adapter: document.lm2:67672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67672)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_62c9b326f1331e78).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67479)

  **Call shape [`XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L67479):**

  ```lm2
  document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2089)

  Source: [expat.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-593) · [LMX adapter: document.lm2:67473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67473)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_eabd178e02e3e11f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67694)

  **Call shape [`XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67694):**

  ```lm2
  document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
  ```

  **C implementation:** [xmlparse.c:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3447)

  Source: [expat.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1116) · [LMX adapter: document.lm2:67685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67685)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_f7993c84d3164ab8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67708)

  **Call shape [`XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67708):**

  ```lm2
  document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
  ```

  **C implementation:** [xmlparse.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3470)

  Source: [expat.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1119) · [LMX adapter: document.lm2:67699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67699)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_47372c1b3b48b66b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67764)

  **Call shape [`XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67764):**

  ```lm2
  document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
  ```

  **C implementation:** [xmlparse.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3499)

  Source: [expat.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1122) · [LMX adapter: document.lm2:67755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67755)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b64ff9a5959b8413).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67794)

  **Call shape [`XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L67794):**

  ```lm2
  document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
  ```

  **C implementation:** [xmlparse.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2006)

  Source: [expat.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-702) · [LMX adapter: document.lm2:67788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67788)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1eeb86dc0a90d0ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67490)

  **Call shape [`XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L67490):**

  ```lm2
  document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2225)

  Source: [expat.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-672) · [LMX adapter: document.lm2:67484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67484)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ffeabc04a4a77d5b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67501)

  **Call shape [`XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L67501):**

  ```lm2
  document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
  ```

  **C implementation:** [xmlparse.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2112)

  Source: [expat.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-604) · [LMX adapter: document.lm2:67495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67495)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_08500afb4606471b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525)

  **Call shape [`XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67525):**

  ```lm2
  document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
  ```

  **C implementation:** [xmlparse.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2151)

  Source: [expat.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-630) · [LMX adapter: document.lm2:67519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67519)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_854408799efbcc16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67549)

  **Call shape [`XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L67549):**

  ```lm2
  document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
  ```

  **C implementation:** [xmlparse.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2070)

  Source: [expat.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-583) · [LMX adapter: document.lm2:67543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67543)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_28d1d33903a48ba3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573)

  **Call shape [`XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67573):**

  ```lm2
  document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
  ```

  **C implementation:** [xmlparse.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2187)

  Source: [expat.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-649) · [LMX adapter: document.lm2:67567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67567)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_a8d752857e97365f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67600)

  **Call shape [`XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L67600):**

  ```lm2
  document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
  ```

  **C implementation:** [xmlparse.c:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2232)

  Source: [expat.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-676) · [LMX adapter: document.lm2:67591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67591)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ffa691af2a3a42cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67850)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L67850):**

  ```lm2
  document\markup\expat\XML_SetUserData(input_parser input_userData)
  ```

  **C implementation:** [xmlparse.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2016)

  Source: [expat.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-706) · [LMX adapter: document.lm2:67844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67844) · [elements.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-86)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_80fe0daacd35fea2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67623)

  **Call shape [`XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L67623):**

  ```lm2
  document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
  ```

  **C implementation:** [xmlparse.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2259)

  Source: [expat.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-250) · [LMX adapter: document.lm2:67616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67616)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_ef0ebe7d44df20aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67329)

  **Call shape [`XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L67329):**

  ```lm2
  document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
  ```

  **C implementation:** [xmlparse.c:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1990)

  Source: [expat.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-747) · [LMX adapter: document.lm2:67321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67321)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_b343026eaf45adf0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

### Positions, errors and parse state

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `code`, `status` | An error code to describe as text, or storage for the current XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67242)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L67242):**

  ```lm2
  document\markup\expat\XML_ErrorString(input_code)
  ```

  **C implementation:** [xmlparse.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3134)

  Source: [expat.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1035) · [LMX adapter: document.lm2:67237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67237) · [elements.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-110)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_47aa5b7890ac2eb4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L68039)

  **Call shape [`XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L68039):**

  ```lm2
  document\markup\expat\XML_ExpatVersion()
  ```

  **C implementation:** [xmlparse.c:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3242)

  Source: [expat.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1039) · [LMX adapter: document.lm2:68034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68034)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_580f9c57f65d092f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L68023)

  **Call shape [`XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L68023):**

  ```lm2
  document\markup\expat\XML_ExpatVersionInfo()
  ```

  **C implementation:** [xmlparse.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3261)

  Source: [expat.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1051) · [LMX adapter: document.lm2:68018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68018)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_0206c199f66d1c0f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3c8b73831a16ce0a)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentByteCount`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2971)

  Source: [xmlparse.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2969) · [expat.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-987) · [LMX description: xlsxio_expat.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_3c8b73831a16ce0a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67094)

  **Call shape [`XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L67094):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteCount64(input_parser)
  ```

  <a id="worked-capi_fa19884b4c447a37"></a>
  **LMX example · `XML_GetCurrentByteCount64`**

  Compare the result of `XML_GetCurrentByteCount64` with a threshold of 16, including the boundary.

  ```lm2
  uint64_t: measured := document\markup\expat\XML_GetCurrentByteCount64(parser)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [xmlparse.c:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2960)

  Source: [expat.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-989) · [LMX adapter: document.lm2:67089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67089)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_fa19884b4c447a37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e5126f02e2cb4ea)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentByteIndex`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:2950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2950)

  Source: [xmlparse.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2948) · [expat.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-979) · [LMX description: xlsxio_expat.lmx:78](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-78)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_2e5126f02e2cb4ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L67076)

  **Call shape [`XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L67076):**

  ```lm2
  document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
  ```

  **C implementation:** [xmlparse.c:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2938)

  Source: [expat.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-980) · [LMX adapter: document.lm2:67071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67071)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dd08d162f8255bfd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8f61b7318e3fdeca)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentColumnNumber`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3068)

  Source: [xmlparse.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3066) · [expat.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-976) · [LMX description: xlsxio_expat.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_8f61b7318e3fdeca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67099)

  **Call shape [`XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L67099):**

  ```lm2
  document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
  ```

  **C implementation:** [xmlparse.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3055)

  Source: [expat.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-977) · [LMX adapter: document.lm2:67089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67089)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_c03f745c58a8484e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1ad544854b5b006b)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetCurrentLineNumber`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3045)

  Source: [xmlparse.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3043) · [expat.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-973) · [LMX description: xlsxio_expat.lmx:82](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_1ad544854b5b006b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67104)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L67104):**

  ```lm2
  document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
  ```

  **C implementation:** [xmlparse.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3032)

  Source: [expat.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-974) · [LMX adapter: document.lm2:67089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67089) · [elements.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_34b7ef32abb4b031).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L67044)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L67044):**

  ```lm2
  document\markup\expat\XML_GetErrorCode(input_parser)
  ```

  **C implementation:** [xmlparse.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2931)

  Source: [expat.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-950) · [LMX adapter: document.lm2:67039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67039) · [elements.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-110)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_73a8f7b613882994).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67872)

  **Call shape [`XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L67872):**

  ```lm2
  document\markup\expat\XML_GetParsingStatus(input_parser input_status)
  ```

  **C implementation:** [xmlparse.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2923)

  Source: [expat.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-868) · [LMX adapter: document.lm2:67866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67866)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_e4b7490eea144f01).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

<a id="example-capi_34b7ef32abb4b031"></a>
#### LMX example · `XML_GetCurrentLineNumber64`

Parse XML with `<root>`, `<item/>` and `</root>` on three lines and no trailing newline. Query Expat’s position at the end.

```lm2
XmlLine:
    document\markup\expat\XML_Parser: parser
    return: uint64_t
    run:
        return: document\markup\expat\XML_GetCurrentLineNumber64(parser)
```

Line numbering starts at one. The current line after the closing tag is 3.

[`XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_34b7ef32abb4b031) · [Reference inputs](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/xlsxio_expat.help.lm2#L61)

**Practical examples**

- [Read XML through Expat events](../../docs/core_catalog/bindings/help/xlsxio_expat.md#scenario-more_data_expat_events)

### Parser buffers and data

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `size`, `len` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Memory/content model allocated by the parser, or a queried property. Offset receives the current input-context position. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67861)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L67861):**

  ```lm2
  document\markup\expat\XML_FreeContentModel(input_parser input_model)
  ```

  **C implementation:** [xmlparse.c:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3078)

  Source: [expat.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1014) · [LMX adapter: document.lm2:67855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67855) · [element_declarations.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=en#line-183)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_87474315b2bf15c3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67085)

  **Call shape [`XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L67085):**

  ```lm2
  document\markup\expat\XML_GetBase(input_parser)
  ```

  **C implementation:** [xmlparse.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2040)

  Source: [expat.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-761) · [LMX adapter: document.lm2:67080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67080)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_373d980f444c88ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67805)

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

  Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

  **Call shape [`XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L67805):**

  ```lm2
  document\markup\expat\XML_GetBuffer(input_parser input_len)
  ```

  **C implementation:** [xmlparse.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2725)

  Source: [expat.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-793) · [LMX adapter: document.lm2:67798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67798) · [elements.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bb3ecd4e78be4eec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67950)

  **Call shape [`XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L67950):**

  ```lm2
  document\markup\expat\XML_GetBuffer64(input_parser input_len)
  ```

  **C implementation:** [xmlparse.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2738)

  Source: [expat.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-797) · [LMX adapter: document.lm2:67943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67943)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_98c2d91e795620fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L67062)

  **Call shape [`XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L67062):**

  ```lm2
  document\markup\expat\XML_GetIdAttributeIndex(input_parser)
  ```

  **C implementation:** [xmlparse.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2054)

  Source: [expat.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-779) · [LMX adapter: document.lm2:67057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67057)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_85a480f05b1d394b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bac70aff323f748c)

  DEPRECATED since Expat 2.9.0.

  **Call form `XML_GetInputContext`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [xmlparse.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3000)

  Source: [xmlparse.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2998) · [expat.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1003) · [LMX description: xlsxio_expat.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_bac70aff323f748c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67938)

  **Call shape [`XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L67938):**

  ```lm2
  document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
  ```

  **C implementation:** [xmlparse.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2979)

  Source: [expat.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1005) · [LMX adapter: document.lm2:67929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67929)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_dd8288bf54fed455).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67722)

  **Call shape [`XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L67722):**

  ```lm2
  document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
  ```

  **C implementation:** [xmlparse.c:3529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3529)

  Source: [expat.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1107) · [LMX adapter: document.lm2:67713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67713)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_714bed509313ae45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67736)

  **Call shape [`XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L67736):**

  ```lm2
  document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
  ```

  **C implementation:** [xmlparse.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3556)

  Source: [expat.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1110) · [LMX adapter: document.lm2:67727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67727)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_10a19c4c3251c35f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67750)

  **Call shape [`XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L67750):**

  ```lm2
  document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
  ```

  **C implementation:** [xmlparse.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3585)

  Source: [expat.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1113) · [LMX adapter: document.lm2:67741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67741)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_165a7bd9809470a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L67067)

  **Call shape [`XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L67067):**

  ```lm2
  document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
  ```

  <a id="worked-capi_7ecae66ef4559ba7"></a>
  **LMX example · `XML_GetSpecifiedAttributeCount`**

  Compare the result of `XML_GetSpecifiedAttributeCount` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := document\markup\expat\XML_GetSpecifiedAttributeCount(parser)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [xmlparse.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2047)

  Source: [expat.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-770) · [LMX adapter: document.lm2:67057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67057)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7ecae66ef4559ba7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67840)

  **Call shape [`XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L67840):**

  ```lm2
  document\markup\expat\XML_MemFree(input_parser input_ptr)
  ```

  **C implementation:** [xmlparse.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3108)

  Source: [expat.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1027) · [LMX adapter: document.lm2:67834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67834)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7704fc04908fea29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_d7a9b4b51bc49ae8)

  **Call form `XML_MemMalloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [xmlparse.c:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3088)

  Source: [expat.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1020) · [LMX description: xlsxio_expat.lmx:99](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-99)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_d7a9b4b51bc49ae8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7bd378b9cde779d8)

  **Call form `XML_MemRealloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [xmlparse.c:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3098)

  Source: [expat.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1024) · [LMX description: xlsxio_expat.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_expat.md#method-capi_7bd378b9cde779d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

### Text, names and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `x` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68295)

  returns the value of the requested tag attribute, or NULL if not found

  **Call shape [`ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L68295):**

  ```lm2
  document\markup\ezxml\ezxml_attr(input_xml input_attr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns the value of the requested tag attribute or NULL if not found

  </details>

  **C implementation:** [ezxml.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-76)

  Source: [ezxml.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-75) · [ezxml.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-93) · [LMX adapter: document.lm2:68287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68287)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_d40db43917262b03).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68241)

  removes a tag along with its subtags without freeing its memory

  **Call shape [`ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L68241):**

  ```lm2
  document\markup\ezxml\ezxml_cut(input_xml)
  ```

  <a id="worked-capi_23e3cb58bf89e52b"></a>
  **LMX example · `ezxml_cut`**

  Collect the inputs of `ezxml_cut` in one method description.

  ```lm2
  ReadEzxmlCut:
      document\markup\ezxml\ezxml_t: xml
      return: document\markup\ezxml\ezxml_t
      run:
          return: document\markup\ezxml\ezxml_cut(xml)
  ```

  Calling `run` yields a `ezxml_t` value that another method of the same input type can receive.

  **C implementation:** [ezxml.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-966)

  Source: [ezxml.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-965) · [ezxml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-150) · [LMX adapter: document.lm2:68235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68235)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_23e3cb58bf89e52b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68251)

  returns parser error message or empty string if none

  **Call shape [`ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L68251):**

  ```lm2
  document\markup\ezxml\ezxml_error(input_xml)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return parser error message or empty string if none

  </details>

  **C implementation:** [ezxml.c:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-827)

  Source: [ezxml.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-826) · [ezxml.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-115) · [LMX adapter: document.lm2:68245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68245)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_faee904cba24c597).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68270)

  frees the memory allocated for an ezxml structure

  **Call shape [`ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L68270):**

  ```lm2
  document\markup\ezxml\ezxml_free(input_xml)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  free the memory allocated for the ezxml structure

  </details>

  **C implementation:** [ezxml.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-784)

  Source: [ezxml.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-783) · [ezxml.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-112) · [LMX adapter: document.lm2:68265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68265)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_29727c81456c35c2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e15635c914c8e95e)

  Traverses the ezxml sturcture to retrieve a specific subtag. Takes a variable length list of tag names and indexes. The argument list must be terminated by either an index of -1 or an empty string tag name. Example: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); This retrieves the title of the 3rd book on the 1st shelf of library. Returns NULL if not found.

  **Call form `ezxml_get`:** variadic arguments require a finite typed specialization

  **C implementation:** [ezxml.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-111)

  Source: [ezxml.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-96) · [LMX description: documents_ezxml.lmx:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdocuments_ezxml.lmx&lang=en#line-48) · [ezxml.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-102) · [LMX description: documents_ezxml.lmx:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdocuments_ezxml.lmx&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e15635c914c8e95e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68392)

  Returns the Nth tag with the same name in the same section at the same depth or NULL if not found. An index of 0 returns the tag given.

  **Call shape [`ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L68392):**

  ```lm2
  document\markup\ezxml\ezxml_idx(input_xml input_idx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns the Nth tag with the same name in the same subsection or NULL if not
  found

  </details>

  **C implementation:** [ezxml.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-69)

  Source: [ezxml.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-67) · [ezxml.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-83) · [LMX adapter: document.lm2:68383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68383)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_e808c9fb7010b0a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68378)

  inserts an existing tag into an ezxml structure

  **Call shape [`ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L68378):**

  ```lm2
  document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
  ```

  **C implementation:** [ezxml.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-849)

  Source: [ezxml.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-848) · [ezxml.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-153) · [LMX adapter: document.lm2:68368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68368)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_6f2046823b043242).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68220)

  returns a new empty ezxml structure with the given root tag name

  **Call shape [`ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L68220):**

  ```lm2
  document\markup\ezxml\ezxml_new(input_name)
  ```

  **C implementation:** [ezxml.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-834)

  Source: [ezxml.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-833) · [ezxml.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-118) · [LMX adapter: document.lm2:68214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68214)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_9bc2d779acaa09fb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68319)

  returns a NULL terminated array of processing instructions for the given target

  **Call shape [`ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L68319):**

  ```lm2
  document\markup\ezxml\ezxml_pi(input_xml input_target)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns a null terminated array of processing instructions for the given
  target

  </details>

  **C implementation:** [ezxml.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-124)

  Source: [ezxml.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-122) · [ezxml.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-108) · [LMX adapter: document.lm2:68311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68311)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_98090be0e798bf9f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68347)

  Sets the given tag attribute or adds a new attribute if not found. A value of NULL will remove the specified attribute. Returns the tag given.

  **Call shape [`ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L68347):**

  ```lm2
  document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
  ```

  **C implementation:** [ezxml.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-918)

  Source: [ezxml.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-916) · [ezxml.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-139) · [LMX adapter: document.lm2:68336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68336)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_de5b4a1fa60dd301).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68405)

  sets a flag for the given tag and returns the tag

  **Call shape [`ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L68405):**

  ```lm2
  document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
  ```

  **C implementation:** [ezxml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-959)

  Source: [ezxml.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-958) · [ezxml.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-147) · [LMX adapter: document.lm2:68397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68397)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_bbe2b58e6c125af7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68331)

  sets the character content for the given tag and returns the tag

  **Call shape [`ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L68331):**

  ```lm2
  document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
  ```

  **C implementation:** [ezxml.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-907)

  Source: [ezxml.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-906) · [ezxml.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-132) · [LMX adapter: document.lm2:68323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68323)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_d1e703225cac16c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68261)

  Converts an ezxml structure back to xml. Returns a string of xml data that must be freed.

  **Call shape [`ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L68261):**

  ```lm2
  document\markup\ezxml\ezxml_toxml(input_xml)
  ```

  **C implementation:** [ezxml.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-745)

  Source: [ezxml.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-743) · [ezxml.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.h&lang=en#line-104) · [LMX adapter: document.lm2:68255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68255)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_3f78ca0b18a71760).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

- [`document\markup\md_html`](../../docs/core_catalog/bindings/document.lm2#L68766)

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

  Read Markdown from the named file or standard input. Example license — MIT.

  **Call shape [`md_html`](../../docs/core_catalog/bindings/document.lm2#L68766):**

  ```lm2
  document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note only contents of   tag is generated. Caller must generate
  HTML header/footer manually before/after calling md_html().

  Params input and input_size specify the Markdown input.
  Callback process_output() gets called with chunks of HTML output.
  (Typical implementation may just output the bytes to a file or append to
  some buffer).
  Param userdata is just propagated back to process_output() callback.
  Param parser_flags are flags from md4c.h propagated to md_parse().
  Param render_flags is bitmask of MD_HTML_FLAG_xxxx.

  Returns -1 on error (if md_parse() fails.)
  Returns 0 on success.

  </details>

  **C implementation:** [md4c-html.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=en#line-618)

  Source: [md4c-html.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-43) · [LMX adapter: document.lm2:68749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68749) · [md4c-html.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59) · [LMX adapter: document.lm2:68749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68749)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_md4c.md#method-capi_cc00007eea7cd145).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown) · [C source: md4c-html.h:59 (md4c: md_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59) · [LMX adapter: document.lm2:68749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68749)

  <a id="scenario-more_data_md4c_html"></a>
  **Convert Markdown to HTML**

  Convert a paragraph containing emphasis and an ampersand. The output callback collects HTML chunks in a bounded buffer and checks space before each copy.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_md4c.lm2"

  Md4CHtml:
      return: int
      run:
          []char: markdown := "Hello **world** & friends.\n\0"
          Md4cNative\OutputBuffer: output
          Standard\memset(@output, 0, sizeof(output))
          Standard\assert(document\markup\md_html(@markdown[0], (cast: (document\markup\md4c\MD_SIZE) Standard\strlen(@markdown[0])), Md4cNative\outputCallback(), @output, 0, 0) = 0)
          Standard\assert(Standard\strcmp(@output\text[0], "<p>Hello <strong>world</strong> &amp; friends.</p>\n") = 0)
          Standard\puts("<p>Hello <strong>world</strong> &amp; friends.</p>")
          return: 0
  ```

  The result contains strong for emphasis and &amp; for the ampersand. Comparing the complete string also checks its trailing newline.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.lm3&lang=en&ref=main#line-1)

- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68848)

  May be called after the last character has been given to yxml_parse(). Returns YXML_OK if the XML document is valid, YXML_EEOF otherwise. Using this function isn't really necessary, but can be used to detect documents that don't end correctly. In particular, an error is returned when the XML document did not contain a (complete) root element, or when the document ended while in a comment or processing instruction.

  **Call shape [`yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L68848):**

  ```lm2
  document\markup\yxml\yxml_eof(input_arg1)
  ```

  **C implementation:** [yxml.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-1053)

  Source: [yxml.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-137) · [LMX adapter: document.lm2:68838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68838) · [yxml.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-143) · [LMX adapter: document.lm2:68838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68838)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_23a6863cfadd7c26).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68833)

  **Call shape [`yxml_init`](../../docs/core_catalog/bindings/document.lm2#L68833):**

  ```lm2
  document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [yxml.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-324)

  Source: [yxml.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-131) · [LMX adapter: document.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68824) · [yxml.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-324)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_9ebfdf3b6695c6fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68806)

  Returns the length of the element name (x->elem), attribute name (x->attr), or PI name (x->pi). This function should ONLY be used directly after the YXML_ELEMSTART, YXML_ATTRSTART or YXML_PISTART (respectively) tokens have been returned by yxml_parse(), calling this at any other time may not give the correct results. This function should also NOT be used on strings other than x->elem, x->attr or x->pi.

  **Call shape [`yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L68806):**

  ```lm2
  document\markup\yxml\yxml_symlen(input_x input_s)
  ```

  **Implementation in header:** [yxml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-156) · [LMX adapter: document.lm2:68796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68796)

  Source: [yxml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-150) · [LMX adapter: document.lm2:68796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68796) · [yxml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-156) · [LMX adapter: document.lm2:68796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68796)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_0a12629201f8dfec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

<a id="example-capi_d40db43917262b03"></a>
#### LMX example · `ezxml_attr`

Look up attribute `id` on `<root/>` using a C string for the name. The document has no default attributes.

```lm2
OptionalIdentifier:
    document\markup\ezxml\ezxml_t: root
    const: @char: attribute
    return: const: @char
    run:
        return: document\markup\ezxml\ezxml_attr(root attribute)
```

The null result distinguishes a missing attribute from an explicit empty string.

[`ezxml_attr`](../../docs/core_catalog/bindings/help/documents_ezxml.md#method-capi_d40db43917262b03) · [Reference inputs](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/documents_ezxml.help.lm2#L65)

**Practical examples**

- [Build an XML tree and preserve its text](../../docs/core_catalog/bindings/help/documents_ezxml.md#scenario-data_ezxml_roundtrip)

<a id="example-capi_0a12629201f8dfec"></a>
#### LMX example · `yxml_symlen`

Pause XML parsing at the opening event for `<root>`. Pass the parser’s current `elem` pointer as `elementName`.

```lm2
RootNameLength:
    @document\markup\yxml\yxml_t: parser
    const: @char: elementName
    return: size_t
    run:
        return: document\markup\yxml\yxml_symlen(parser elementName)
```

The name `root` occupies 4 bytes. Measure it before advancing the parser to the next event.

[`yxml_symlen`](../../docs/core_catalog/bindings/help/documents_yxml.md#method-capi_0a12629201f8dfec) · [Reference inputs](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/documents_yxml.help.lm2#L65)

**Practical examples**

- [Read XML events one byte at a time](../../docs/core_catalog/bindings/help/documents_yxml.md#scenario-data_yxml_stream)

<a id="purpose-configuration"></a>
## Extensions, options and resources

Gumbo distinguishes original tag spelling from normalized names. String slices reference source bytes; release parse output using the options with which it was created.

| Arguments | Meaning and use |
| --- | --- |
| `options`, `output` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | A Gumbo tag/attribute name or string range. A vector contains parsed-tree elements; element identifies the item to find. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68619)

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

  Supply an HTML file. Example license — Apache-2.0.

  **Call shape [`gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L68619):**

  ```lm2
  document\markup\gumbo\gumbo_destroy_output(input_options input_output)
  ```

  **C implementation:** [parser.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4177)

  Source: [gumbo.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-664) · [LMX adapter: document.lm2:68611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68611) · [gumbo.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-665) · [LMX adapter: document.lm2:68611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68611)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_be734616003b04fd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:665 (gumbo: gumbo_destroy_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-665) · [LMX adapter: document.lm2:68611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68611)

- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68633)

  Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists. This uses a case-insensitive match, as HTML is case-insensitive.

  **Call shape [`gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L68633):**

  ```lm2
  document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
  ```

  **C implementation:** [attribute.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fattribute.c&lang=en#line-28)

  Source: [gumbo.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-280) · [LMX adapter: document.lm2:68624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68624) · [gumbo.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-285) · [LMX adapter: document.lm2:68624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68624)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_ae6679635bb5e163).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:285 (gumbo: gumbo_get_attribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-285) · [LMX adapter: document.lm2:68624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68624)

- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68680)

  Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer.

  **Call shape [`gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L68680):**

  ```lm2
  document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer. Instead, we provide this helper function that clients can use to rename SVG tags as appropriate. Returns the case-normalized SVG tagname if a replacement is found, or NULL if no normalization is called for. The return value is static data and owned by the library.

  </details>

  **C implementation:** [parser.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-1671)

  Source: [gumbo.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-186) · [LMX adapter: document.lm2:68670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68670) · [gumbo.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-198) · [LMX adapter: document.lm2:68670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68670)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_dd70a688154d68a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:198 (gumbo: gumbo_normalize_svg_tagname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-198) · [LMX adapter: document.lm2:68670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68670)

- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68531)

  Returns the normalized (usually all-lowercased, except for foreign content) tag name for an GumboTag enum. Return value is static data owned by the library.

  **Call shape [`gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L68531):**

  ```lm2
  document\markup\gumbo\gumbo_normalized_tagname(input_tag)
  ```

  **C implementation:** [tag.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-35)

  Source: [gumbo.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-167) · [LMX adapter: document.lm2:68524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68524) · [gumbo.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-172) · [LMX adapter: document.lm2:68524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68524)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_0e1e4b31c44256f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:172 (gumbo: gumbo_normalized_tagname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-172) · [LMX adapter: document.lm2:68524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68524)

- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68659)

  Compares two GumboStringPieces, and returns true if they're equal or false otherwise.

  **Call shape [`gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L68659):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
  ```

  **C implementation:** [string_piece.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=en#line-30)

  Source: [gumbo.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-99) · [LMX adapter: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68651) · [gumbo.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-103) · [LMX adapter: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68651)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_cafcbfab56552dae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:103 (gumbo: gumbo_string_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-103) · [LMX adapter: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68651)

- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68666)

  Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.

  **Call shape [`gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L68666):**

  ```lm2
  document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
  ```

  **C implementation:** [string_piece.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=en#line-36)

  Source: [gumbo.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-106) · [LMX adapter: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68651) · [gumbo.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-110) · [LMX adapter: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68651)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_b28737df7f011191).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:110 (gumbo: gumbo_string_equals_ignore_case)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-110) · [LMX adapter: document.lm2:68651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68651)

- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68564)

  Converts a tag name string (which may be in upper or mixed case) to a tag enum. The `tag` version expects `tagname` to be NULL-terminated

  **Call shape [`gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L68564):**

  ```lm2
  document\markup\gumbo\gumbo_tag_enum(input_tagname)
  ```

  <a id="worked-capi_1e16ec3fea535930"></a>
  **LMX example · `gumbo_tag_enum`**

  Collect the inputs of `gumbo_tag_enum` in one method description.

  ```lm2
  ReadGumboTagEnum:
      const: @char: tagname
      return: document\markup\gumbo\GumboTag
      run:
          return: document\markup\gumbo\gumbo_tag_enum(tagname)
  ```

  Calling `run` yields a `GumboTag` value that another method of the same input type can receive.

  **C implementation:** [tag.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-93)

  Source: [gumbo.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-200) · [LMX adapter: document.lm2:68557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68557) · [gumbo.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-204) · [LMX adapter: document.lm2:68557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68557)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_1e16ec3fea535930).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:204 (gumbo: gumbo_tag_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-204) · [LMX adapter: document.lm2:68557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68557)

- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68646)

  Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately. The tag name is in the original case and shares a buffer with the original text, to simplify memory management. Behavior is undefined if a string-piece that doesn't represent an HTML tag (<tagname> or </tagname>) is passed in. If the string piece is completely empty (NULL data pointer), then this function will exit successfully as a no-op.

  **Call shape [`gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L68646):**

  ```lm2
  document\markup\gumbo\gumbo_tag_from_original_text(input_text)
  ```

  **C implementation:** [tag.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-40)

  Source: [gumbo.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-174) · [LMX adapter: document.lm2:68638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68638) · [gumbo.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-184) · [LMX adapter: document.lm2:68638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68638)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_7888b70b8f37675f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:184 (gumbo: gumbo_tag_from_original_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-184) · [LMX adapter: document.lm2:68638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68638)

- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68576)

  **Call shape [`gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L68576):**

  ```lm2
  document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
  ```

  **C implementation:** [tag.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-80)

  Source: [gumbo.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-205) · [LMX adapter: document.lm2:68569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68569)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_b63b50c074d02711).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:205 (gumbo: gumbo_tagn_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-205) · [LMX adapter: document.lm2:68569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68569)

- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68590)

  Returns the first index at which an element appears in this vector (testing by pointer equality), or -1 if it never does.

  **Call shape [`gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L68590):**

  ```lm2
  document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
  ```

  **C implementation:** [vector.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fvector.c&lang=en#line-85)

  Source: [gumbo.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-138) · [LMX adapter: document.lm2:68581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68581) · [gumbo.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-142) · [LMX adapter: document.lm2:68581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68581)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_2671948aec07e0bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [C source: gumbo.h:142 (gumbo: gumbo_vector_index_of)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=en#line-142) · [LMX adapter: document.lm2:68581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68581)

<a id="example-capi_cafcbfab56552dae"></a>
### LMX example · `gumbo_string_equals`

Two text slices occupy different addresses. Each holds the three bytes `abc`. Set both `GumboStringPiece` lengths to 3.

```lm2
SameText:
    const: @document\markup\gumbo\GumboStringPiece: first
    const: @document\markup\gumbo\GumboStringPiece: second
    return: native_bool
    run:
        return: document\markup\gumbo\gumbo_string_equals(first second)
```

The comparison returns true because the lengths and contents match.

[`gumbo_string_equals`](../../docs/core_catalog/bindings/help/documents_gumbo.md#method-capi_cafcbfab56552dae) · [Reference inputs](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L50) · [Call check](../../docs/core_catalog/bindings/documents_gumbo.help.lm2#L64)

**Practical examples**

- [Read an attribute from a repaired HTML tree](../../docs/core_catalog/bindings/help/documents_gumbo.md#scenario-more_data_gumbo_html)
