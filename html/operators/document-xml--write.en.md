# Streaming output and serialization

Streaming output and serialization — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107358) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-write"></a>
## Streaming output and serialization

A writer opens and closes elements in sequence and writes attributes and text. Saving an existing tree and canonicalization are separate output modes with their own options.

### Sequential XML writing

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Element/attribute name/namespace, text and length; format receives formatting values. Indent/quotechar/standalone controls XML serialization. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L120199)

  Deallocate all the resources associated to the writer

  **Call shape [`xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L120199):**

  ```lm2
  document\xml\libxml2\xmlFreeTextWriter(input_writer)
  ```

  **C implementation:** [xmlwriter.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-447)

  Source: [xmlwriter.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-441) · [xmlwriter.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-49) · [LMX adapter: document.lm2:120194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120194)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f964c6f06adf350).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L118925)

  Constructors & Destructor

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L118925):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriter(input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new xmlTextWriter structure using an xmlOutputBuffer
  NOTE: the `out` parameter will be deallocated when the writer is closed
  (if the call succeed.)

  </details>

  **C implementation:** [xmlwriter.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-166)

  Source: [xmlwriter.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-157) · [xmlwriter.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-33) · [LMX adapter: document.lm2:118918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118918)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a366f744942abbe8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L110508)

  Create a new xmlTextWriter structure with `doc` as output

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L110508):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterDoc(input_doc input_compression)
  ```

  **C implementation:** [xmlwriter.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-337)

  Source: [xmlwriter.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-329) · [xmlwriter.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-45) · [LMX adapter: document.lm2:110499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110499)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_322d9762552e0acb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L108597)

  Create a new xmlTextWriter structure with `uri` as output

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L108597):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterFilename(input_uri input_compression)
  ```

  <a id="worked-capi_f300d6ea54c56519"></a>
  **LMX example · `xmlNewTextWriterFilename`**

  Save the address returned by `xmlNewTextWriterFilename` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlTextWriter: address := document\xml\libxml2\xmlNewTextWriterFilename(uri compression)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xmlwriter.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-225)

  Source: [xmlwriter.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-217) · [xmlwriter.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-39) · [LMX adapter: document.lm2:108588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f300d6ea54c56519).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L110877)

  **Call shape [`xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L110877):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterMemory(input_buf input_compression)
  ```

  **C implementation:** [xmlwriter.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-259)

  Source: [xmlwriter.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-41) · [LMX adapter: document.lm2:110870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110870)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f440a3c1dcc377db).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L113651)

  **Call shape [`xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L113651):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterPushParser(input_ctxt input_compression)
  ```

  **C implementation:** [xmlwriter.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-295)

  Source: [xmlwriter.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-43) · [LMX adapter: document.lm2:113643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113643)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9e86eef5c6dd226d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L112098)

  Create a new xmlTextWriter structure with `doc` as output starting at `node`

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L112098):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterTree(input_doc input_node input_compression)
  ```

  **C implementation:** [xmlwriter.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-396)

  Source: [xmlwriter.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-386) · [xmlwriter.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-47) · [LMX adapter: document.lm2:112087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12b9cc3105653c08).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L120092)

  Flushes and closes the output buffer.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L120092):**

  ```lm2
  document\xml\libxml2\xmlTextWriterClose(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [xmlwriter.c:4098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4098)

  Source: [xmlwriter.c:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4089) · [xmlwriter.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-481) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bf1b107c2a55d00c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L120099)

  End the current xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L120099):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndAttribute(input_writer)
  ```

  **C implementation:** [xmlwriter.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1854)

  Source: [xmlwriter.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1847) · [xmlwriter.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-200) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7b219363f4f15c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L120106)

  End an xml CDATA section.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L120106):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndCDATA(input_writer)
  ```

  **C implementation:** [xmlwriter.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2593)

  Source: [xmlwriter.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2586) · [xmlwriter.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-283) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efff81943ea33e80).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L120113)

  End the current xml comment.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L120113):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndComment(input_writer)
  ```

  **C implementation:** [xmlwriter.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-775)

  Source: [xmlwriter.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-768) · [xmlwriter.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-72) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d72d942b01a0c37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L120148)

  End an xml document. All open elements are closed, and the content is flushed to the output.

  **Result:** the bytes written or -1 in case of error

  **Call shape [`xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L120148):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDocument(input_writer)
  ```

  **C implementation:** [xmlwriter.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-605)

  Source: [xmlwriter.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-597) · [xmlwriter.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-64) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2aa374913e5915f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L120155)

  End the current xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L120155):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndElement(input_writer)
  ```

  **C implementation:** [xmlwriter.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1073)

  Source: [xmlwriter.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1066) · [xmlwriter.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-100) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dbcd6bd04f5d285b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L120162)

  End the current xml PI.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L120162):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndPI(input_writer)
  ```

  **C implementation:** [xmlwriter.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2379)

  Source: [xmlwriter.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2372) · [xmlwriter.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-254) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c1cfc730847821d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L120169)

  misc

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L120169):**

  ```lm2
  document\xml\libxml2\xmlTextWriterFlush(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Flush the output buffer.

  </details>

  **C implementation:** [xmlwriter.c:4074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4074)

  Source: [xmlwriter.c:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4067) · [xmlwriter.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-477) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4dd08a59b906a586).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L120176)

  End the current xml element. Writes an end tag even if the element is empty

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L120176):**

  ```lm2
  document\xml\libxml2\xmlTextWriterFullEndElement(input_writer)
  ```

  **C implementation:** [xmlwriter.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1163)

  Source: [xmlwriter.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1156) · [xmlwriter.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-101) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf5620fb7538f0fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L115554)

  Indentation

  **Result:** -1 on error or 0 otherwise.

  **Call shape [`xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L115554):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndent(input_writer input_indent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set indentation output. indent = 0 do not indentation. indent > 0 do indentation.

  </details>

  **C implementation:** [xmlwriter.c:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4425)

  Source: [xmlwriter.c:4417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4417) · [xmlwriter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-464) · [LMX adapter: document.lm2:115545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dba8415bb8a9a184).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115734)

  Set string indentation.

  **Result:** -1 on error or 0 otherwise.

  **Call shape [`xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115734):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndentString(input_writer input_str)
  ```

  **C implementation:** [xmlwriter.c:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4444)

  Source: [xmlwriter.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4436) · [xmlwriter.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-470) · [LMX adapter: document.lm2:115725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115725)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7400c859c4f0b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L116059)

  Set the character used for quoting attributes.

  **Result:** -1 on error or 0 otherwise.

  **Call shape [`xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L116059):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetQuoteChar(input_writer input_quotechar)
  ```

  **C implementation:** [xmlwriter.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4467)

  Source: [xmlwriter.c:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4459) · [xmlwriter.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-474) · [LMX adapter: document.lm2:116050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116050)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c76b122887941fe7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115697)

  Attributes

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115697):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttribute(input_writer input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml attribute.

  </details>

  **C implementation:** [xmlwriter.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1694)

  Source: [xmlwriter.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1686) · [xmlwriter.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-186) · [LMX adapter: document.lm2:115688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115688)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c4c1b9751481adc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116020)

  Start an xml attribute with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116020):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttributeNS(input_writer input_prefix input_name input_namespaceURI)
  ```

  **C implementation:** [xmlwriter.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1758)

  Source: [xmlwriter.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1748) · [xmlwriter.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-192) · [LMX adapter: document.lm2:116009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116009)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_51d6c54f1f9dc74c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L120183)

  CDATA

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L120183):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartCDATA(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml CDATA section.

  </details>

  **C implementation:** [xmlwriter.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2516)

  Source: [xmlwriter.c:2509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2509) · [xmlwriter.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-279) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_445775d7c72902ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L120190)

  Comments

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L120190):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartComment(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml comment.

  </details>

  **C implementation:** [xmlwriter.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-693)

  Source: [xmlwriter.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-686) · [xmlwriter.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-67) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_42df5c5263484510).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L115468)

  Document

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L115468):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDocument(input_writer input_version input_encoding input_standalone)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start a new xml document

  </details>

  **C implementation:** [xmlwriter.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-487)

  Source: [xmlwriter.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-477) · [xmlwriter.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-56) · [LMX adapter: document.lm2:115457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115457)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f1ad92701837bd4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115721)

  Elements

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115721):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElement(input_writer input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml element.

  </details>

  **C implementation:** [xmlwriter.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-914)

  Source: [xmlwriter.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-906) · [xmlwriter.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-87) · [LMX adapter: document.lm2:115688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115688)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d70c0ea22e04b775).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L116030)

  Start an xml element with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L116030):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElementNS(input_writer input_prefix input_name input_namespaceURI)
  ```

  **C implementation:** [xmlwriter.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1009)

  Source: [xmlwriter.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-999) · [xmlwriter.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-93) · [LMX adapter: document.lm2:116009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116009)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ec99a7302cd4bec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115747)

  PI's

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115747):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartPI(input_writer input_target)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml PI.

  </details>

  **C implementation:** [xmlwriter.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2285)

  Source: [xmlwriter.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2277) · [xmlwriter.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-248) · [LMX adapter: document.lm2:115738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_70f43218b35103d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115843)

  Write an xml attribute.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115843):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttribute(input_writer input_name input_content)
  ```

  **C implementation:** [xmlwriter.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1956)

  Source: [xmlwriter.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1947) · [xmlwriter.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-217) · [LMX adapter: document.lm2:115833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12394be7de5ff0c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115968)

  Write an xml attribute.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115968):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttributeNS(input_writer input_prefix input_name input_namespaceURI input_content)
  ```

  **C implementation:** [xmlwriter.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2055)

  Source: [xmlwriter.c:2044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2044) · [xmlwriter.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-237) · [LMX adapter: document.lm2:115956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115956)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd79abee99e49b98).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L115487)

  Write an base64 encoded xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  NOTE: No safety check is done on the length of data. This check is
  something that should happen outside of this call, the caller
  should know better the actual data and if it's reaching the end
  of the buffer or not.

  **Call shape [`xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L115487):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBase64(input_writer input_data input_start input_len)
  ```

  **C implementation:** [xmlwriter.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1562)

  Source: [xmlwriter.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1547) · [xmlwriter.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-179) · [LMX adapter: document.lm2:115473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115473)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0409ee84414de91d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L115497)

  Write a BinHex encoded xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L115497):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBinHex(input_writer input_data input_start input_len)
  ```

  **C implementation:** [xmlwriter.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1650)

  Source: [xmlwriter.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1640) · [xmlwriter.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-182) · [LMX adapter: document.lm2:115473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115473)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60469bf6ec859a17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115660)

  Write an xml CDATA.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115660):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteCDATA(input_writer input_content)
  ```

  **C implementation:** [xmlwriter.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2686)

  Source: [xmlwriter.c:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2678) · [xmlwriter.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-297) · [LMX adapter: document.lm2:115651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08e95ffd135b1431).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115668)

  Write an xml comment.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115668):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteComment(input_writer input_content)
  ```

  **C implementation:** [xmlwriter.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-884)

  Source: [xmlwriter.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-876) · [xmlwriter.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-82) · [LMX adapter: document.lm2:115651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f4f947d61970eda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L115870)

  Write an xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L115870):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElement(input_writer input_name input_content)
  ```

  **C implementation:** [xmlwriter.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2147)

  Source: [xmlwriter.c:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2138) · [xmlwriter.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-118) · [LMX adapter: document.lm2:115833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a47cbc874f0db43).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L115979)

  Write an xml element with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L115979):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElementNS(input_writer input_prefix input_name input_namespaceURI input_content)
  ```

  **C implementation:** [xmlwriter.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2248)

  Source: [xmlwriter.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2237) · [xmlwriter.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-138) · [LMX adapter: document.lm2:115956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115956)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e5c0476d3b338007).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4209693626ab5d74)

  Attributes conveniency functions

  **Call form `xmlTextWriterWriteFormatAttribute`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1902)

  Source: [xmlwriter.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-203) · [LMX description: scientific_formats_libxml2.lmx:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1419) · [xmlwriter.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-207) · [LMX description: scientific_formats_libxml2.lmx:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1419)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4209693626ab5d74).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4bb53c15b801076)

  **Call form `xmlTextWriterWriteFormatAttributeNS`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1991)

  Source: [xmlwriter.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-223) · [LMX description: scientific_formats_libxml2.lmx:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1420) · [xmlwriter.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4bb53c15b801076).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f810a9ca559ef992)

  CDATA conveniency functions

  **Call form `xmlTextWriterWriteFormatCDATA`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2636)

  Source: [xmlwriter.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-285) · [LMX description: scientific_formats_libxml2.lmx:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1421) · [xmlwriter.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-289) · [LMX description: scientific_formats_libxml2.lmx:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1421)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f810a9ca559ef992).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2766b5505befa70)

  **Call form `xmlTextWriterWriteFormatComment`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-831)

  Source: [xmlwriter.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-74) · [LMX description: scientific_formats_libxml2.lmx:1422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1422) · [xmlwriter.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2766b5505befa70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d643f76b34902ffc)

  Elements conveniency functions

  **Call form `xmlTextWriterWriteFormatElement`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2093)

  Source: [xmlwriter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-104) · [LMX description: scientific_formats_libxml2.lmx:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1427) · [xmlwriter.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-108) · [LMX description: scientific_formats_libxml2.lmx:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1427)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d643f76b34902ffc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b81ec6489c863e6f)

  **Call form `xmlTextWriterWriteFormatElementNS`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2184)

  Source: [xmlwriter.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-124) · [LMX description: scientific_formats_libxml2.lmx:1428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1428) · [xmlwriter.c:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b81ec6489c863e6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081eaaf6ea14dce5)

  PI conveniency functions

  **Call form `xmlTextWriterWriteFormatPI`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2431)

  Source: [xmlwriter.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-256) · [LMX description: scientific_formats_libxml2.lmx:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1429) · [xmlwriter.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-260) · [LMX description: scientific_formats_libxml2.lmx:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081eaaf6ea14dce5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f85729d097a805b)

  Text

  **Call form `xmlTextWriterWriteFormatRaw`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1246)

  Source: [xmlwriter.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-148) · [LMX description: scientific_formats_libxml2.lmx:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1430) · [xmlwriter.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-152) · [LMX description: scientific_formats_libxml2.lmx:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f85729d097a805b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d658fc9a698e6d2c)

  **Call form `xmlTextWriterWriteFormatString`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1364)

  Source: [xmlwriter.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-165) · [LMX description: scientific_formats_libxml2.lmx:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1431) · [xmlwriter.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1359)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d658fc9a698e6d2c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L115884)

  Write an xml PI.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L115884):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWritePI(input_writer input_target input_content)
  ```

  **C implementation:** [xmlwriter.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2484)

  Source: [xmlwriter.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2475) · [xmlwriter.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-270) · [LMX adapter: document.lm2:115874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed5c3f84f146df1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115676)

  Write a raw xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115676):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRaw(input_writer input_content)
  ```

  **C implementation:** [xmlwriter.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1350)

  Source: [xmlwriter.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1342) · [xmlwriter.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-163) · [LMX adapter: document.lm2:115651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_001db19dfc4ffded).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L115828)

  Write an xml text. TODO: what about entities and special chars??

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L115828):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRawLen(input_writer input_content input_len)
  ```

  **C implementation:** [xmlwriter.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1298)

  Source: [xmlwriter.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1288) · [xmlwriter.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-160) · [LMX adapter: document.lm2:115817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115817)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_384f8b7fd1dd37dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115684)

  Write an xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115684):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteString(input_writer input_content)
  ```

  **C implementation:** [xmlwriter.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1417)

  Source: [xmlwriter.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1409) · [xmlwriter.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-176) · [LMX adapter: document.lm2:115651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115651)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb5942106a8fce7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L115765)

  Write a formatted xml attribute.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L115765):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttribute(input_writer input_name input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1927)

  Source: [xmlwriter.c:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1917) · [xmlwriter.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-212) · [LMX adapter: document.lm2:115752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0612086db41bb0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115923)

  Write a formatted xml attribute.with namespace support

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115923):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttributeNS(input_writer input_prefix input_name input_namespaceURI input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2021)

  Source: [xmlwriter.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2009) · [xmlwriter.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-230) · [LMX adapter: document.lm2:115908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21c51a6288be8c15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L115513)

  Write a formatted xml CDATA.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L115513):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatCDATA(input_writer input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2659)

  Source: [xmlwriter.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2650) · [xmlwriter.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-293) · [LMX adapter: document.lm2:115502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34ad78704ab11f1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L115522)

  Write an xml comment.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L115522):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatComment(input_writer input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-854)

  Source: [xmlwriter.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-845) · [xmlwriter.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-78) · [LMX adapter: document.lm2:115502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_154ae328099b0bc9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L115795)

  Write a formatted xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L115795):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElement(input_writer input_name input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2118)

  Source: [xmlwriter.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2108) · [xmlwriter.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-113) · [LMX adapter: document.lm2:115752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1716460a78ed5bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L115935)

  Write a formatted xml element with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L115935):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElementNS(input_writer input_prefix input_name input_namespaceURI input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2214)

  Source: [xmlwriter.c:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2202) · [xmlwriter.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-131) · [LMX adapter: document.lm2:115908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115908)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_85f6b6be13e9579e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L115812)

  Write a formatted xml PI.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L115812):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatPI(input_writer input_target input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2455)

  Source: [xmlwriter.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2445) · [xmlwriter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-265) · [LMX adapter: document.lm2:115799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115799)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a417bac402a16d81).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L115531)

  Write a formatted raw xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L115531):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatRaw(input_writer input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1269)

  Source: [xmlwriter.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1260) · [xmlwriter.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-156) · [LMX adapter: document.lm2:115502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4b35e4024f4f4262).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L115540)

  Write a formatted xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L115540):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatString(input_writer input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1390)

  Source: [xmlwriter.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1381) · [xmlwriter.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-170) · [LMX adapter: document.lm2:115502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_99312b0b5c0d0b41).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Canonical representation

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Canonicalization mode, included namespace prefixes and comment flag. Nodes/callback selects visible nodes; buf/doc_txt_ptr receives output. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112056)

  Dumps the canonized image of given XML document into memory. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** the number of bytes written on success or a negative value on fail

  **Call shape [`xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112056):**

  ```lm2
  document\xml\libxml2\xmlC14NDocDumpMemory(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_doc_txt_ptr)
  ```

  **C implementation:** [c14n.c:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1949)

  Source: [c14n.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1929) · [c14n.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=en#line-69) · [LMX adapter: document.lm2:112035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112035)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b99d2abfcb89f538).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L112030)

  Dumps the canonized image of given XML document into the file. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** the number of bytes written success or a negative value on fail

  **Call shape [`xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L112030):**

  ```lm2
  document\xml\libxml2\xmlC14NDocSave(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_filename input_compression)
  ```

  **C implementation:** [c14n.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-2017)

  Source: [c14n.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1995) · [c14n.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=en#line-77) · [LMX adapter: document.lm2:112007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112007)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef50975a63be125a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L112082)

  Dumps the canonized image of given XML document into the provided buffer. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** non-negative value on success or a negative value on fail

  **Call shape [`xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L112082):**

  ```lm2
  document\xml\libxml2\xmlC14NDocSaveTo(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_buf)
  ```

  <a id="worked-capi_dea37c9eaf9b2cb1"></a>
  **LMX example · `xmlC14NDocSaveTo`**

  Compare the result of `xmlC14NDocSaveTo` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\xml\libxml2\xmlC14NDocSaveTo(doc nodes mode inclusive_ns_prefixes with_comments buf)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [c14n.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1916)

  Source: [c14n.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1896) · [c14n.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=en#line-61) · [LMX adapter: document.lm2:112061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112061)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dea37c9eaf9b2cb1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L112335)

  Dumps the canonized image of given XML document into the provided buffer. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** non-negative value on success or a negative value on fail

  **Call shape [`xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L112335):**

  ```lm2
  document\xml\libxml2\xmlC14NExecute(input_doc input_is_visible_callback input_user_data input_mode input_inclusive_ns_prefixes input_with_comments input_buf)
  ```

  **C implementation:** [c14n.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1817)

  Source: [c14n.c:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1795) · [c14n.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fc14n.h&lang=en#line-102) · [LMX adapter: document.lm2:112313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112313)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1298cc12afd044f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Saving trees and dumping nodes

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Serialization destination: a file, stream or returned buffer/length. Encoding/format/options controls representation; depth sets the node’s initial output level. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110810)

  Serialize an XML node to an xmlBuf.

  **Result:** the number of bytes written to the buffer, in case of error 0
  is returned or `buf` stores the error

  **Call shape [`xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110810):**

  ```lm2
  document\xml\libxml2\xmlBufNodeDump(input_buf input_doc input_cur input_level input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the document's encoding. If the document has no encoding,
  uses ASCII without an encoding declaration.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  </details>

  **C implementation:** [xmlsave.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2237)

  Source: [xmlsave.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2218) · [tree.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1366) · [LMX adapter: document.lm2:110796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110796)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a4ac688324c4399).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L109151)

  Dump a buffer to a `FILE`.

  **Result:** the number of bytes written

  **Call shape [`xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L109151):**

  ```lm2
  document\xml\libxml2\xmlBufferDump(input_file input_buf)
  ```

  **C implementation:** [buf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-918)

  Source: [buf.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-910) · [tree.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1515) · [LMX adapter: document.lm2:109142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_569cdf7d61562147).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109129)

  Dumps debug information for the attribute

  **Call shape [`xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109129):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttr(input_output input_attr input_depth)
  ```

  **C implementation:** [debugXML.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1322)

  Source: [debugXML.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1314) · [debugXML.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-35) · [LMX adapter: document.lm2:109120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62fe382e38060088).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109137)

  Dumps debug information for the attribute list

  **Call shape [`xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109137):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttrList(input_output input_attr input_depth)
  ```

  **C implementation:** [debugXML.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1360)

  Source: [debugXML.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1352) · [debugXML.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-39) · [LMX adapter: document.lm2:109120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1281cf3974d1b511).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L109204)

  Dumps debug information for the document, it's recursive

  **Call shape [`xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L109204):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocument(input_output input_doc)
  ```

  **C implementation:** [debugXML.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1461)

  Source: [debugXML.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1454) · [debugXML.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-58) · [LMX adapter: document.lm2:109197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5804733e2d982c49).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L109211)

  Dumps debug information concerning the document, not recursive

  **Call shape [`xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L109211):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocumentHead(input_output input_doc)
  ```

  **C implementation:** [debugXML.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1441)

  Source: [debugXML.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1434) · [debugXML.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-55) · [LMX adapter: document.lm2:109197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8499191bfa6a5041).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109274)

  Dumps debug information for the element node, it is recursive

  **Call shape [`xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109274):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNode(input_output input_node input_depth)
  ```

  **C implementation:** [debugXML.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1400)

  Source: [debugXML.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1392) · [debugXML.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-47) · [LMX adapter: document.lm2:109265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ca8cca5ccff6143).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109282)

  Dumps debug information for the list of element node, it is recursive

  **Call shape [`xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109282):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNodeList(input_output input_node input_depth)
  ```

  **C implementation:** [debugXML.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1421)

  Source: [debugXML.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1413) · [debugXML.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-51) · [LMX adapter: document.lm2:109265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10fd7f3a7f3b55bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109290)

  Dumps debug information for the element node, it is not recursive

  **Call shape [`xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109290):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpOneNode(input_output input_node input_depth)
  ```

  **C implementation:** [debugXML.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1380)

  Source: [debugXML.c:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1372) · [debugXML.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-43) · [LMX adapter: document.lm2:109265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d326aa55083b7c46).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L109115)

  The standard Dump routines.

  **Call shape [`xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L109115):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpString(input_output input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Dumps information about the string, shorten it if necessary

  </details>

  **C implementation:** [debugXML.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1292)

  Source: [debugXML.c:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1285) · [debugXML.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-28) · [LMX adapter: document.lm2:109108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9278adc48fe1e69e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L109179)

  Serialize an XML document to a `FILE`.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L109179):**

  ```lm2
  document\xml\libxml2\xmlDocDump(input_f input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the document's encoding. If the document has no encoding,
  uses ASCII without an encoding declaration.

  </details>

  **C implementation:** [xmlsave.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2545)

  Source: [xmlsave.c:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2534) · [tree.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1352) · [LMX adapter: document.lm2:109170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10457cc8f1ff0594).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L111895)

  Saving.

  **Call shape [`xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L111895):**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemory(input_cur input_mem input_size input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Same as #xmlDocDumpFormatMemoryEnc with `encoding` set to
  NULL.

  </details>

  **C implementation:** [xmlsave.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2484)

  Source: [xmlsave.c:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2474) · [tree.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1324) · [LMX adapter: document.lm2:111884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55568629a1123f38).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111879)

  Serialize an XML document to memory.

  **Call shape [`xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111879):**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemoryEnc(input_out_doc input_doc_txt_ptr input_doc_txt_len input_txt_encoding input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, uses the document's encoding. If the
  document has no encoding, serializes as ASCII without an
  encoding declaration.

  It is up to the caller of this function to free the returned
  memory with #xmlFree.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  </details>

  **C implementation:** [xmlsave.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2427)

  Source: [xmlsave.c:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2406) · [tree.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1342) · [LMX adapter: document.lm2:111866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b92e08624b4ddde3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L111845)

  Same as #xmlDocDumpFormatMemoryEnc with `encoding` set to NULL and `format` set to 0.

  **Call shape [`xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L111845):**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemory(input_cur input_mem input_size)
  ```

  **C implementation:** [xmlsave.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2470)

  Source: [xmlsave.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2461) · [tree.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1333) · [LMX adapter: document.lm2:111836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111836)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_222a2d00e72756f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111861)

  Same as #xmlDocDumpFormatMemoryEnc with `format` set to 0.

  **Call shape [`xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111861):**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemoryEnc(input_out_doc input_doc_txt_ptr input_doc_txt_len input_txt_encoding)
  ```

  **C implementation:** [xmlsave.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2498)

  Source: [xmlsave.c:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2488) · [tree.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1337) · [LMX adapter: document.lm2:111850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111850)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5c48b4fa67bf984).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109234)

  Serialize an XML document to a `FILE`.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109234):**

  ```lm2
  document\xml\libxml2\xmlDocFormatDump(input_f input_cur input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the document's encoding. If the document has no encoding,
  uses ASCII without an encoding declaration.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  </details>

  **C implementation:** [xmlsave.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2519)

  Source: [xmlsave.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2504) · [tree.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1348) · [LMX adapter: document.lm2:109223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa5faef366f0e075).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L109248)

  Serialize an XML node to a `FILE`.

  **Call shape [`xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L109248):**

  ```lm2
  document\xml\libxml2\xmlElemDump(input_f input_doc input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the document's encoding. If the document has no encoding,
  uses ASCII without an encoding declaration.

  </details>

  **C implementation:** [xmlsave.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2286)

  Source: [xmlsave.c:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2275) · [tree.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1355) · [LMX adapter: document.lm2:109239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a9268995096e8c44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L116854)

  **Call shape [`xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L116854):**

  ```lm2
  document\xml\libxml2\xmlMemoryDump()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This feature was removed.

  </details>

  **C implementation:** [xmlmemory.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-342)

  Source: [xmlmemory.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-338) · [xmlmemory.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-176) · [LMX adapter: document.lm2:116791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116791)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d20656f54fc31940).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L111023)

  Serialize an XML node to an xmlBuffer.

  **Result:** the number of bytes written to the buffer or -1 in case of error

  **Call shape [`xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L111023):**

  ```lm2
  document\xml\libxml2\xmlNodeDump(input_buf input_doc input_cur input_level input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Uses the document's encoding. If the document has no encoding,
  uses ASCII without an encoding declaration.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  Since this is using xmlBuffer structures it is limited to 2GB and
  somewhat deprecated, use #xmlNodeDumpOutput instead.

  </details>

  **C implementation:** [xmlsave.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2195)

  Source: [xmlsave.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2175) · [tree.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1372) · [LMX adapter: document.lm2:111009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111009)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1031107e374fdf2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L113525)

  Serialize an XML node to an output buffer.

  **Call shape [`xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L113525):**

  ```lm2
  document\xml\libxml2\xmlNodeDumpOutput(input_buf input_doc input_cur input_level input_format input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, uses the document's encoding. If the
  document has no encoding, serializes as ASCII without an
  encoding declaration.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  </details>

  **C implementation:** [xmlsave.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2332)

  Source: [xmlsave.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2314) · [tree.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1388) · [LMX adapter: document.lm2:113511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e0753e9d235098bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L119630)

  Close a document saving context, i.e. make sure that all buffered input has been processed and free the context struct.

  **Result:** the number of bytes written or -1 in case of error.

  **Call shape [`xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L119630):**

  ```lm2
  document\xml\libxml2\xmlSaveClose(input_ctxt)
  ```

  **C implementation:** [xmlsave.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2053)

  Source: [xmlsave.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2045) · [xmlsave.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-124) · [LMX adapter: document.lm2:119622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119622)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c841f1c4e5deccbd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L114910)

  Serialize a document.

  **Result:** 0 on success or -1 in case of error.

  **Call shape [`xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L114910):**

  ```lm2
  document\xml\libxml2\xmlSaveDoc(input_ctxt input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the save context has no encoding, uses the document's
  encoding. If the document has no encoding, uses ASCII
  without an encoding declaration.

  </details>

  **C implementation:** [xmlsave.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1958)

  Source: [xmlsave.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1946) · [xmlsave.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-115) · [LMX adapter: document.lm2:114901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114901)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0860dfe99e9ce1f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L108782)

  Same as #xmlSaveFormatFileEnc with `encoding` set to NULL and `format` set to 0.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L108782):**

  ```lm2
  document\xml\libxml2\xmlSaveFile(input_filename input_cur)
  ```

  **C implementation:** [xmlsave.c:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2676)

  Source: [xmlsave.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2667) · [tree.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1359) · [LMX adapter: document.lm2:108773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108773)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e417947c678b84e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108798)

  Same as #xmlSaveFormatFileEnc with `format` set to 0.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108798):**

  ```lm2
  document\xml\libxml2\xmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  **C implementation:** [xmlsave.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2650)

  Source: [xmlsave.c:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2641) · [tree.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1402) · [LMX adapter: document.lm2:108787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108787)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1f7221852e4dbe1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L113488)

  Same as #xmlSaveFormatFileTo with `format` set to 0.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L113488):**

  ```lm2
  document\xml\libxml2\xmlSaveFileTo(input_buf input_cur input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  WARNING: This calls #xmlOutputBufferClose and frees `buf`.

  </details>

  **C implementation:** [xmlsave.c:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2560)

  Source: [xmlsave.c:2549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2549) · [tree.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1379) · [LMX adapter: document.lm2:113477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8fcfc7bcf1b268e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L119649)

  Close a document saving context, i.e. make sure that all buffered input has been processed and free the context struct.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L119649):**

  ```lm2
  document\xml\libxml2\xmlSaveFinish(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [xmlsave.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2073)

  Source: [xmlsave.c:2063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2063) · [xmlsave.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-126) · [LMX adapter: document.lm2:119641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119641)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9cbd0f4e2ef75c21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L119637)

  Flush a document saving context, i.e. make sure that all buffered input has been processed.

  **Result:** the number of bytes written or -1 in case of error.

  **Call shape [`xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L119637):**

  ```lm2
  document\xml\libxml2\xmlSaveFlush(input_ctxt)
  ```

  **C implementation:** [xmlsave.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2038)

  Source: [xmlsave.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2030) · [xmlsave.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-122) · [LMX adapter: document.lm2:119622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119622)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b2ad0aba5e8f3dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L108833)

  Same as #xmlSaveFormatFileEnc with `encoding` set to NULL.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L108833):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFile(input_filename input_cur input_format)
  ```

  **C implementation:** [xmlsave.c:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2663)

  Source: [xmlsave.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2654) · [tree.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1362) · [LMX adapter: document.lm2:108822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108822)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bed783019d5354bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108817)

  Serialize an XML document to a file using the given encoding. If `filename` is `"-"`, stdout is used. This is potentially insecure and might be changed in a future version.

  **Result:** the number of bytes written or -1 in case of error.

  **Call shape [`xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108817):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileEnc(input_filename input_cur input_encoding input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, uses the document's encoding. If the
  document has no encoding, serializes as ASCII without an
  encoding declaration.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  </details>

  **C implementation:** [xmlsave.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2619)

  Source: [xmlsave.c:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2600) · [tree.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1396) · [LMX adapter: document.lm2:108803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108803)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a8d941351233f38e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L113506)

  Serialize an XML document to an output buffer.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L113506):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileTo(input_buf input_cur input_encoding input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the output buffer already uses a (non-default) encoding,
  `encoding` is ignored. If the output buffer has no encoding
  and `encoding` is NULL, uses the document's encoding or
  ASCII without an encoding declaration.

  Note that `format` only works if the document was parsed with
  XML_PARSE_NOBLANKS.

  WARNING: This calls #xmlOutputBufferClose and frees `buf`.

  </details>

  **C implementation:** [xmlsave.c:2584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2584)

  Source: [xmlsave.c:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2564) · [tree.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1383) · [LMX adapter: document.lm2:113493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113493)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1e1acc8ab5f5dda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L114936)

  **Call shape [`xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L114936):**

  ```lm2
  document\xml\libxml2\xmlSaveSetAttrEscape(input_ctxt input_escape)
  ```

  **C implementation:** [xmlsave.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2119)

  Source: [xmlsave.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-136) · [LMX adapter: document.lm2:114929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_415120cae7ab856c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L114944)

  Set a custom escaping function to be used for text in element content.

  **Result:** 0 if successful or -1 in case of error.

  **Call shape [`xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L114944):**

  ```lm2
  document\xml\libxml2\xmlSaveSetEscape(input_ctxt input_escape)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [xmlsave.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2102)

  Source: [xmlsave.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2091) · [xmlsave.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-132) · [LMX adapter: document.lm2:114929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_93d699c67bc6b0e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L114896)

  Sets the indent string.

  **Result:** 0 on success, -1 if the string is NULL, empty or too long.

  **Call shape [`xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L114896):**

  ```lm2
  document\xml\libxml2\xmlSaveSetIndentString(input_ctxt input_indent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [xmlsave.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-126)

  Source: [xmlsave.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-116) · [xmlsave.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-128) · [LMX adapter: document.lm2:114887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114887)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_180810aff79fbe27).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L110865)

  Create a document saving context serializing to a buffer with the encoding and the options given.

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L110865):**

  ```lm2
  document\xml\libxml2\xmlSaveToBuffer(input_buffer input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, #xmlSaveDoc uses the document's
  encoding and #xmlSaveTree uses UTF-8.

  This function doesn't allow to distinguish unsupported
  encoding errors from failed memory allocations.

  </details>

  **C implementation:** [xmlsave.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1896)

  Source: [xmlsave.c:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1879) · [xmlsave.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-103) · [LMX adapter: document.lm2:110854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110854)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8b07baa831618539).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L109022)

  Create a document saving context serializing to a file descriptor with the encoding and the options given.

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L109022):**

  ```lm2
  document\xml\libxml2\xmlSaveToFd(input_fd input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, #xmlSaveDoc uses the document's
  encoding and #xmlSaveTree uses UTF-8.

  This function doesn't allow to distinguish unsupported
  encoding errors from failed memory allocations.

  </details>

  **C implementation:** [xmlsave.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1831)

  Source: [xmlsave.c:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1815) · [xmlsave.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-94) · [LMX adapter: document.lm2:109011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109011)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52656886fb11136a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L108372)

  Create a document saving context serializing to a filename with the encoding and the options given.

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L108372):**

  ```lm2
  document\xml\libxml2\xmlSaveToFilename(input_filename input_encoding input_options)
  ```

  <a id="worked-capi_a38d72ab1a75df72"></a>
  **LMX example · `xmlSaveToFilename`**

  Save the address returned by `xmlSaveToFilename` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlSaveCtxt: address := document\xml\libxml2\xmlSaveToFilename(filename encoding options)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, #xmlSaveDoc uses the document's
  encoding and #xmlSaveTree uses UTF-8.

  This function doesn't allow to distinguish unsupported
  encoding errors from failed memory allocations.

  </details>

  **C implementation:** [xmlsave.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1862)

  Source: [xmlsave.c:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1846) · [xmlsave.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-98) · [LMX adapter: document.lm2:108362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108362)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a38d72ab1a75df72).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L116738)

  Create a document saving context serializing to a file descriptor with the encoding and the options given

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L116738):**

  ```lm2
  document\xml\libxml2\xmlSaveToIO(input_iowrite input_ioclose input_ioctx input_encoding input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `encoding` is NULL, #xmlSaveDoc uses the document's
  encoding and #xmlSaveTree uses UTF-8.

  This function doesn't allow to distinguish unsupported
  encoding errors from failed memory allocations.

  </details>

  **C implementation:** [xmlsave.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1929)

  Source: [xmlsave.c:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1911) · [xmlsave.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-108) · [LMX adapter: document.lm2:116723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116723)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37b5b089d6a2777c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L114924)

  Serialize a subtree starting.

  **Result:** 0 on success or -1 in case of error.

  **Call shape [`xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L114924):**

  ```lm2
  document\xml\libxml2\xmlSaveTree(input_ctxt input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the save context has no encoding, uses UTF-8.

  </details>

  **C implementation:** [xmlsave.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1978)

  Source: [xmlsave.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1968) · [xmlsave.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-118) · [LMX adapter: document.lm2:114915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114915)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_261239023c73e34b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L120211)

  Save the URI as an escaped string

  **Result:** a new string (to be deallocated by caller)

  **Call shape [`xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L120211):**

  ```lm2
  document\xml\libxml2\xmlSaveUri(input_uri)
  ```

  **C implementation:** [uri.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1095)

  Source: [uri.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1088) · [uri.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-80) · [LMX adapter: document.lm2:120204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb287e5237da073a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Output buffers and handlers

| Arguments | Meaning and use |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | An XML output buffer, encoding converter and text; escaping/func controls special-character handling, and compression selects file-output compression level. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L118214)

  Create a buffered parser output

  **Result:** the new parser output or NULL

  **Call shape [`xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L118214):**

  ```lm2
  document\xml\libxml2\xmlAllocOutputBuffer(input_encoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Consumes `encoder` but not in error case.

  </details>

  **C implementation:** [xmlIO.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1367)

  Source: [xmlIO.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1358) · [xmlIO.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-260) · [LMX adapter: document.lm2:118207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73b04a39def6ae26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117069)

  Interfaces for output

  **Call shape [`xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117069):**

  ```lm2
  document\xml\libxml2\xmlCleanupOutputCallbacks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  clears the entire output callback table. this includes the
  compiled-in I/O callbacks.

  </details>

  **C implementation:** [xmlIO.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2916)

  Source: [xmlIO.c:2911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2911) · [xmlIO.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-250) · [LMX adapter: document.lm2:117052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4e97c1d4329d480).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L118896)

  flushes and close the output I/O channel and free up all the associated resources

  **Result:** the number of byte written or a negative xmlParserErrors
  code in case of error.

  **Call shape [`xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L118896):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferClose(input_out)
  ```

  **C implementation:** [xmlIO.c:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1442)

  Source: [xmlIO.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1433) · [xmlIO.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-306) · [LMX adapter: document.lm2:118889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118889)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db934eeb98f96844).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L110989)

  Create a buffered output for the progressive saving to a xmlBuffer

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L110989):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateBuffer(input_buffer input_encoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Consumes `encoder` but not in error case.

  </details>

  **C implementation:** [xmlIO.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1805)

  Source: [xmlIO.c:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1795) · [xmlIO.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-272) · [LMX adapter: document.lm2:110980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110980)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f75335fb3259095).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109036)

  Create a buffered output for the progressive saving to a file descriptor

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109036):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFd(input_fd input_encoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Consumes `encoder` but not in error case.

  </details>

  **C implementation:** [xmlIO.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2072)

  Source: [xmlIO.c:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2061) · [xmlIO.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-276) · [LMX adapter: document.lm2:109027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109027)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fded63219b9b0f2c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109165)

  Create a buffered output for the progressive saving to a `FILE *` buffered C I/O.

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109165):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFile(input_file input_encoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Consumes `encoder` but not in error case.

  </details>

  **C implementation:** [xmlIO.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1778)

  Source: [xmlIO.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1767) · [xmlIO.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-268) · [LMX adapter: document.lm2:109156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d854bcf78f18bcfe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108768)

  **Call shape [`xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108768):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilename(input_URI input_encoder input_compression)
  ```

  **C implementation:** [xmlIO.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1726)

  Source: [xmlIO.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-263) · [LMX adapter: document.lm2:108759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34743bbdecfaf56c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121334)

  Registers a callback for URI output file handling

  **Result:** the old value of the registration function

  **Call shape [`xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121334):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilenameDefault(input_func)
  ```

  **C implementation:** [xmlIO.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2196)

  Source: [xmlIO.c:2189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2189) · [xmlIO.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-386) · [LMX adapter: document.lm2:121327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ea57ec8c5cc7171).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116756)

  Create a buffered output for the progressive saving to an I/O handler

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116756):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateIO(input_iowrite input_ioclose input_ioctx input_encoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Consumes `encoder` but not in error case.

  </details>

  **C implementation:** [xmlIO.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2145)

  Source: [xmlIO.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2132) · [xmlIO.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-280) · [LMX adapter: document.lm2:116743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116743)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ca4fc0a24c76870).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L118903)

  flushes the output I/O channel

  **Result:** the number of byte written or -1 in case of error.

  **Call shape [`xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L118903):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferFlush(input_out)
  ```

  **C implementation:** [xmlIO.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2647)

  Source: [xmlIO.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2640) · [xmlIO.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-304) · [LMX adapter: document.lm2:118889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118889)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_13b82fdb17174b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L118914)

  Couple of APIs to get the output without digging into the buffers

  **Result:** a pointer to the data or NULL in case of error

  **Call shape [`xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L118914):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetContent(input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gives a pointer to the data currently held in the output buffer

  </details>

  **C implementation:** [xmlIO.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1826)

  Source: [xmlIO.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1819) · [xmlIO.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-285) · [LMX adapter: document.lm2:118907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118907)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36fa4478a7f839b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L118936)

  Gives the length of the data currently held in the output buffer

  **Result:** 0 in case or error or no data is held, the size otherwise

  **Call shape [`xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L118936):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetSize(input_out)
  ```

  <a id="worked-capi_b0acfb2bbc0c99d1"></a>
  **LMX example · `xmlOutputBufferGetSize`**

  Compare the result of `xmlOutputBufferGetSize` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\xml\libxml2\xmlOutputBufferGetSize(givenOut)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [xmlIO.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1843)

  Source: [xmlIO.c:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1836) · [xmlIO.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-289) · [LMX adapter: document.lm2:118929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b0acfb2bbc0c99d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L113454)

  Write the content of the array in the output I/O buffer This routine handle the I18N transcoding from internal UTF-8 The buffer is lossless, i.e. will store in case of partial or delayed writes.

  **Result:** the number of chars immediately written, or -1
  in case of error.

  **Call shape [`xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L113454):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWrite(input_out input_len input_buf)
  ```

  **C implementation:** [xmlIO.c:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2395)

  Source: [xmlIO.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2382) · [xmlIO.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-292) · [LMX adapter: document.lm2:113442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f6d0793594d4e3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L113472)

  Write the content of the string in the output I/O buffer This routine escapes the characters and then handle the I18N transcoding from internal UTF-8 The buffer is lossless, i.e. will store in case of partial or delayed writes.

  **Result:** the number of chars immediately written, or -1
  in case of error.

  **Call shape [`xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L113472):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteEscape(input_out input_str input_escaping)
  ```

  **C implementation:** [xmlIO.c:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2500)

  Source: [xmlIO.c:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2486) · [xmlIO.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-299) · [LMX adapter: document.lm2:113459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113459)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d4fc24572133ff98).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L113437)

  Write the content of the string in the output I/O buffer This routine handle the I18N transcoding from internal UTF-8 The buffer is lossless, i.e. will store in case of partial or delayed writes.

  **Result:** the number of chars immediately written, or -1
  in case of error.

  **Call shape [`xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L113437):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteString(input_out input_str)
  ```

  **C implementation:** [xmlIO.c:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2572)

  Source: [xmlIO.c:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2560) · [xmlIO.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-296) · [LMX adapter: document.lm2:113427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113427)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8817d99457424eef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116928)

  Remove the top output callbacks from the output stack. This includes the compiled-in I/O.

  **Result:** the number of output callback registered or -1 in case of error.

  **Call shape [`xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116928):**

  ```lm2
  document\xml\libxml2\xmlPopOutputCallbacks()
  ```

  **C implementation:** [xmlIO.c:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2899)

  Source: [xmlIO.c:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2892) · [xmlIO.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-256) · [LMX adapter: document.lm2:116892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116892)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_597b58c48751e0e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117105)

  Registers the default compiled-in I/O handlers.

  **Call shape [`xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117105):**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultOutputCallbacks()
  ```

  **C implementation:** [xmlIO.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2888)

  Source: [xmlIO.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2884) · [xmlIO.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-258) · [LMX adapter: document.lm2:117052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c6005aa2e9838ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116718)

  Register a new set of I/O callback for handling output.

  **Result:** the registered handler number or -1 in case of error

  **Call shape [`xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116718):**

  ```lm2
  document\xml\libxml2\xmlRegisterOutputCallbacks(input_matchFunc input_openFunc input_writeFunc input_closeFunc)
  ```

  **C implementation:** [xmlIO.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2869)

  Source: [xmlIO.c:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2859) · [xmlIO.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-309) · [LMX adapter: document.lm2:116705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d4f6ddc2648ac69f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L108199)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L108199):**

  ```lm2
  document\xml\libxml2\xmlThrDefIndentTreeOutput(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Indenting is enabled by default. Use the xmlsave.h API
  and xmlSaveOption XML_SAVE_NO_INDENT to disable indenting.

  </details>

  **C implementation:** [globals.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-936)

  Source: [globals.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-927) · [xmlsave.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-141) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0364f717beb39877).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121345)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121345):**

  ```lm2
  document\xml\libxml2\xmlThrDefOutputBufferCreateFilenameDefault(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Call #xmlOutputBufferCreateFilenameDefault
  in each thread.

  </details>

  **C implementation:** [globals.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1143)

  Source: [globals.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1133) · [xmlIO.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-390) · [LMX adapter: document.lm2:121338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121338)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c482a96539f60f02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L108232)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L108232):**

  ```lm2
  document\xml\libxml2\xmlThrDefSaveNoEmptyTags(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use the xmlsave.h API and xmlSaveOption XML_SAVE_NO_EMPTY.

  </details>

  **C implementation:** [globals.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-970)

  Source: [globals.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-962) · [xmlsave.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-147) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_618b0caaca492424).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L108104)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L108104):**

  ```lm2
  document\xml\libxml2\xmlThrDefTreeIndentString(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use the xmlsave.h API and #xmlSaveSetIndentString.

  </details>

  **C implementation:** [globals.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-953)

  Source: [globals.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-945) · [xmlsave.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlsave.h&lang=en#line-144) · [LMX adapter: document.lm2:108097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108097)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d5698732d6328ba6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
