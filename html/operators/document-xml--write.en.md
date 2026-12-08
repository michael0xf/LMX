# Streaming output and serialization

Streaming output and serialization — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107393) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-write"></a>
## Streaming output and serialization

A writer opens and closes elements in sequence and writes attributes and text. Saving an existing tree and canonicalization are separate output modes with their own options.

### Sequential XML writing

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Element/attribute name/namespace, text and length; format receives formatting values. Indent/quotechar/standalone controls XML serialization. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L120394)

  Deallocate all the resources associated to the writer

  **Call shape [`xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L120394):**

  ```lm2
  document\xml\libxml2\xmlFreeTextWriter(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-447)

  Source: [xmlwriter.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L441) · [xmlwriter.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f964c6f06adf350).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L119120)

  Constructors & Destructor

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L119120):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriter(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-166)

  Source: [xmlwriter.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L157) · [xmlwriter.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a366f744942abbe8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L110558)

  Create a new xmlTextWriter structure with `doc` as output

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L110558):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterDoc(input_doc input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-337)

  Source: [xmlwriter.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L329) · [xmlwriter.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_322d9762552e0acb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L108628)

  Create a new xmlTextWriter structure with `uri` as output

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L108628):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterFilename(input_uri input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-225)

  Source: [xmlwriter.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L217) · [xmlwriter.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f300d6ea54c56519).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L110940)

  **Call shape [`xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L110940):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterMemory(input_buf input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-259)

  Source: [xmlwriter.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f440a3c1dcc377db).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L113769)

  **Call shape [`xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L113769):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterPushParser(input_ctxt input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-295)

  Source: [xmlwriter.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9e86eef5c6dd226d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L112173)

  Create a new xmlTextWriter structure with `doc` as output starting at `node`

  **Result:** the new xmlTextWriter or NULL in case of error

  **Call shape [`xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L112173):**

  ```lm2
  document\xml\libxml2\xmlNewTextWriterTree(input_doc input_node input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-396)

  Source: [xmlwriter.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L386) · [xmlwriter.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12b9cc3105653c08).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L120287)

  Flushes and closes the output buffer.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L120287):**

  ```lm2
  document\xml\libxml2\xmlTextWriterClose(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:4098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4098)

  Source: [xmlwriter.c:4089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4089) · [xmlwriter.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bf1b107c2a55d00c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L120294)

  End the current xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L120294):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndAttribute(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1854)

  Source: [xmlwriter.c:1847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1847) · [xmlwriter.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7b219363f4f15c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L120301)

  End an xml CDATA section.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L120301):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndCDATA(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2593)

  Source: [xmlwriter.c:2586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2586) · [xmlwriter.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efff81943ea33e80).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L120308)

  End the current xml comment.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L120308):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndComment(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-775)

  Source: [xmlwriter.c:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L768) · [xmlwriter.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d72d942b01a0c37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L120343)

  End an xml document. All open elements are closed, and the content is flushed to the output.

  **Result:** the bytes written or -1 in case of error

  **Call shape [`xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L120343):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDocument(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-605)

  Source: [xmlwriter.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L597) · [xmlwriter.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2aa374913e5915f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L120350)

  End the current xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L120350):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndElement(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1073)

  Source: [xmlwriter.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1066) · [xmlwriter.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dbcd6bd04f5d285b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L120357)

  End the current xml PI.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L120357):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndPI(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2379)

  Source: [xmlwriter.c:2372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2372) · [xmlwriter.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c1cfc730847821d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L120364)

  misc

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L120364):**

  ```lm2
  document\xml\libxml2\xmlTextWriterFlush(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:4074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4074)

  Source: [xmlwriter.c:4067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4067) · [xmlwriter.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4dd08a59b906a586).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L120371)

  End the current xml element. Writes an end tag even if the element is empty

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L120371):**

  ```lm2
  document\xml\libxml2\xmlTextWriterFullEndElement(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1163)

  Source: [xmlwriter.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1156) · [xmlwriter.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf5620fb7538f0fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L115701)

  Indentation

  **Result:** -1 on error or 0 otherwise.

  **Call shape [`xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L115701):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndent(input_writer input_indent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4425)

  Source: [xmlwriter.c:4417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4417) · [xmlwriter.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dba8415bb8a9a184).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115889)

  Set string indentation.

  **Result:** -1 on error or 0 otherwise.

  **Call shape [`xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115889):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetIndentString(input_writer input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4444)

  Source: [xmlwriter.c:4436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4436) · [xmlwriter.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7400c859c4f0b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L116232)

  Set the character used for quoting attributes.

  **Result:** -1 on error or 0 otherwise.

  **Call shape [`xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L116232):**

  ```lm2
  document\xml\libxml2\xmlTextWriterSetQuoteChar(input_writer input_quotechar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-4467)

  Source: [xmlwriter.c:4459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L4459) · [xmlwriter.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c76b122887941fe7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115852)

  Attributes

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115852):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttribute(input_writer input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1694)

  Source: [xmlwriter.c:1686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1686) · [xmlwriter.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c4c1b9751481adc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116191)

  Start an xml attribute with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116191):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartAttributeNS(input_writer input_prefix input_name input_namespaceURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1758)

  Source: [xmlwriter.c:1748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1748) · [xmlwriter.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_51d6c54f1f9dc74c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L120378)

  CDATA

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L120378):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartCDATA(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2516)

  Source: [xmlwriter.c:2509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2509) · [xmlwriter.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_445775d7c72902ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L120385)

  Comments

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L120385):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartComment(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-693)

  Source: [xmlwriter.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L686) · [xmlwriter.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_42df5c5263484510).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L115614)

  Document

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L115614):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDocument(input_writer input_version input_encoding input_standalone)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-487)

  Source: [xmlwriter.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L477) · [xmlwriter.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f1ad92701837bd4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115876)

  Elements

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115876):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElement(input_writer input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-914)

  Source: [xmlwriter.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L906) · [xmlwriter.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d70c0ea22e04b775).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L116201)

  Start an xml element with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L116201):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartElementNS(input_writer input_prefix input_name input_namespaceURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1009)

  Source: [xmlwriter.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L999) · [xmlwriter.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ec99a7302cd4bec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115902)

  PI's

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115902):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartPI(input_writer input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2285)

  Source: [xmlwriter.c:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2277) · [xmlwriter.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_70f43218b35103d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115999)

  Write an xml attribute.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115999):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttribute(input_writer input_name input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1956)

  Source: [xmlwriter.c:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1947) · [xmlwriter.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12394be7de5ff0c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116135)

  Write an xml attribute.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116135):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteAttributeNS(input_writer input_prefix input_name input_namespaceURI input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2055)

  Source: [xmlwriter.c:2044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2044) · [xmlwriter.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd79abee99e49b98).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L115634)

  Write an base64 encoded xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  NOTE: No safety check is done on the length of data. This check is
  something that should happen outside of this call, the caller
  should know better the actual data and if it's reaching the end
  of the buffer or not.

  **Call shape [`xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L115634):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBase64(input_writer input_data input_start input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1562)

  Source: [xmlwriter.c:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1547) · [xmlwriter.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0409ee84414de91d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L115644)

  Write a BinHex encoded xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L115644):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteBinHex(input_writer input_data input_start input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1650)

  Source: [xmlwriter.c:1640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1640) · [xmlwriter.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60469bf6ec859a17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115815)

  Write an xml CDATA.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115815):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteCDATA(input_writer input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2686)

  Source: [xmlwriter.c:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2678) · [xmlwriter.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08e95ffd135b1431).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115823)

  Write an xml comment.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115823):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteComment(input_writer input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-884)

  Source: [xmlwriter.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L876) · [xmlwriter.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f4f947d61970eda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L116026)

  Write an xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L116026):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElement(input_writer input_name input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2147)

  Source: [xmlwriter.c:2138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2138) · [xmlwriter.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a47cbc874f0db43).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L116146)

  Write an xml element with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L116146):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteElementNS(input_writer input_prefix input_name input_namespaceURI input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2248)

  Source: [xmlwriter.c:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2237) · [xmlwriter.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e5c0476d3b338007).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4209693626ab5d74)

  Attributes conveniency functions

  **Call form `xmlTextWriterWriteFormatAttribute`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1902)

  Source: [xmlwriter.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L203) · [xmlwriter.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4209693626ab5d74).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4bb53c15b801076)

  **Call form `xmlTextWriterWriteFormatAttributeNS`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1991)

  Source: [xmlwriter.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L223) · [xmlwriter.c:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4bb53c15b801076).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f810a9ca559ef992)

  CDATA conveniency functions

  **Call form `xmlTextWriterWriteFormatCDATA`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2636)

  Source: [xmlwriter.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L285) · [xmlwriter.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f810a9ca559ef992).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2766b5505befa70)

  **Call form `xmlTextWriterWriteFormatComment`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-831)

  Source: [xmlwriter.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L74) · [xmlwriter.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2766b5505befa70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d643f76b34902ffc)

  Elements conveniency functions

  **Call form `xmlTextWriterWriteFormatElement`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2093)

  Source: [xmlwriter.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L104) · [xmlwriter.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d643f76b34902ffc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b81ec6489c863e6f)

  **Call form `xmlTextWriterWriteFormatElementNS`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2184)

  Source: [xmlwriter.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L124) · [xmlwriter.c:2179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b81ec6489c863e6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081eaaf6ea14dce5)

  PI conveniency functions

  **Call form `xmlTextWriterWriteFormatPI`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2431)

  Source: [xmlwriter.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L256) · [xmlwriter.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_081eaaf6ea14dce5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f85729d097a805b)

  Text

  **Call form `xmlTextWriterWriteFormatRaw`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1246)

  Source: [xmlwriter.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L148) · [xmlwriter.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f85729d097a805b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d658fc9a698e6d2c)

  **Call form `xmlTextWriterWriteFormatString`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1364)

  Source: [xmlwriter.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L165) · [xmlwriter.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1359)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d658fc9a698e6d2c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L116041)

  Write an xml PI.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L116041):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWritePI(input_writer input_target input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2484)

  Source: [xmlwriter.c:2475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2475) · [xmlwriter.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed5c3f84f146df1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115831)

  Write a raw xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115831):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRaw(input_writer input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1350)

  Source: [xmlwriter.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1342) · [xmlwriter.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_001db19dfc4ffded).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L115983)

  Write an xml text. TODO: what about entities and special chars??

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L115983):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteRawLen(input_writer input_content input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1298)

  Source: [xmlwriter.c:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1288) · [xmlwriter.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_384f8b7fd1dd37dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115839)

  Write an xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115839):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteString(input_writer input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1417)

  Source: [xmlwriter.c:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1409) · [xmlwriter.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eb5942106a8fce7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L115920)

  Write a formatted xml attribute.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L115920):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttribute(input_writer input_name input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1927)

  Source: [xmlwriter.c:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1917) · [xmlwriter.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0612086db41bb0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116084)

  Write a formatted xml attribute.with namespace support

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L116084):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatAttributeNS(input_writer input_prefix input_name input_namespaceURI input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2021)

  Source: [xmlwriter.c:2009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2009) · [xmlwriter.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21c51a6288be8c15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L115660)

  Write a formatted xml CDATA.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L115660):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatCDATA(input_writer input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2659)

  Source: [xmlwriter.c:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2650) · [xmlwriter.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34ad78704ab11f1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L115669)

  Write an xml comment.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L115669):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatComment(input_writer input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-854)

  Source: [xmlwriter.c:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L845) · [xmlwriter.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_154ae328099b0bc9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L115950)

  Write a formatted xml element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L115950):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElement(input_writer input_name input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2118)

  Source: [xmlwriter.c:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2108) · [xmlwriter.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1716460a78ed5bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L116096)

  Write a formatted xml element with namespace support.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L116096):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatElementNS(input_writer input_prefix input_name input_namespaceURI input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2214)

  Source: [xmlwriter.c:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2202) · [xmlwriter.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_85f6b6be13e9579e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L115967)

  Write a formatted xml PI.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L115967):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatPI(input_writer input_target input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2455)

  Source: [xmlwriter.c:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2445) · [xmlwriter.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a417bac402a16d81).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L115678)

  Write a formatted raw xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L115678):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatRaw(input_writer input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1269)

  Source: [xmlwriter.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1260) · [xmlwriter.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4b35e4024f4f4262).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L115687)

  Write a formatted xml text.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L115687):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatString(input_writer input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-1390)

  Source: [xmlwriter.c:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L1381) · [xmlwriter.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_99312b0b5c0d0b41).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Canonical representation

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Canonicalization mode, included namespace prefixes and comment flag. Nodes/callback selects visible nodes; buf/doc_txt_ptr receives output. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112131)

  Dumps the canonized image of given XML document into memory. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** the number of bytes written on success or a negative value on fail

  **Call shape [`xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112131):**

  ```lm2
  document\xml\libxml2\xmlC14NDocDumpMemory(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_doc_txt_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [c14n.c:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1949)

  Source: [c14n.c:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1929) · [c14n.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b99d2abfcb89f538).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L112105)

  Dumps the canonized image of given XML document into the file. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** the number of bytes written success or a negative value on fail

  **Call shape [`xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L112105):**

  ```lm2
  document\xml\libxml2\xmlC14NDocSave(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_filename input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [c14n.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-2017)

  Source: [c14n.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1995) · [c14n.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef50975a63be125a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L112157)

  Dumps the canonized image of given XML document into the provided buffer. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** non-negative value on success or a negative value on fail

  **Call shape [`xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L112157):**

  ```lm2
  document\xml\libxml2\xmlC14NDocSaveTo(input_doc input_nodes input_mode input_inclusive_ns_prefixes input_with_comments input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [c14n.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1916)

  Source: [c14n.c:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1896) · [c14n.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dea37c9eaf9b2cb1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L112414)

  Dumps the canonized image of given XML document into the provided buffer. For details see "Canonical XML" (http://www.w3.org/TR/xml-c14n) or "Exclusive XML Canonicalization" (http://www.w3.org/TR/xml-exc-c14n)

  **Result:** non-negative value on success or a negative value on fail

  **Call shape [`xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L112414):**

  ```lm2
  document\xml\libxml2\xmlC14NExecute(input_doc input_is_visible_callback input_user_data input_mode input_inclusive_ns_prefixes input_with_comments input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [c14n.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fc14n.c&lang=en#line-1817)

  Source: [c14n.c:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/c14n.c#L1795) · [c14n.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1298cc12afd044f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Canonical XML](https://en.wikipedia.org/wiki/Canonical_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Saving trees and dumping nodes

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Serialization destination: a file, stream or returned buffer/length. Encoding/format/options controls representation; depth sets the node’s initial output level. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110873)

  Serialize an XML node to an xmlBuf.

  **Result:** the number of bytes written to the buffer, in case of error 0
  is returned or `buf` stores the error

  **Call shape [`xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L110873):**

  ```lm2
  document\xml\libxml2\xmlBufNodeDump(input_buf input_doc input_cur input_level input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2237)

  Source: [xmlsave.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2218) · [tree.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1366)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a4ac688324c4399).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L109184)

  Dump a buffer to a `FILE`.

  **Result:** the number of bytes written

  **Call shape [`xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L109184):**

  ```lm2
  document\xml\libxml2\xmlBufferDump(input_file input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [buf.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-918)

  Source: [buf.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/buf.c#L910) · [tree.h:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_569cdf7d61562147).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109162)

  Dumps debug information for the attribute

  **Call shape [`xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109162):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttr(input_output input_attr input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1322)

  Source: [debugXML.c:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1314) · [debugXML.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62fe382e38060088).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109170)

  Dumps debug information for the attribute list

  **Call shape [`xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109170):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpAttrList(input_output input_attr input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1360)

  Source: [debugXML.c:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1352) · [debugXML.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1281cf3974d1b511).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L109237)

  Dumps debug information for the document, it's recursive

  **Call shape [`xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L109237):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocument(input_output input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1461)

  Source: [debugXML.c:1454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1454) · [debugXML.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5804733e2d982c49).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L109244)

  Dumps debug information concerning the document, not recursive

  **Call shape [`xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L109244):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDocumentHead(input_output input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1441)

  Source: [debugXML.c:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1434) · [debugXML.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8499191bfa6a5041).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109307)

  Dumps debug information for the element node, it is recursive

  **Call shape [`xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109307):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNode(input_output input_node input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1400)

  Source: [debugXML.c:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1392) · [debugXML.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ca8cca5ccff6143).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109315)

  Dumps debug information for the list of element node, it is recursive

  **Call shape [`xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109315):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpNodeList(input_output input_node input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1421)

  Source: [debugXML.c:1413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1413) · [debugXML.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10fd7f3a7f3b55bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109323)

  Dumps debug information for the element node, it is not recursive

  **Call shape [`xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109323):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpOneNode(input_output input_node input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1380)

  Source: [debugXML.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1372) · [debugXML.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d326aa55083b7c46).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L109148)

  The standard Dump routines.

  **Call shape [`xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L109148):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpString(input_output input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1292)

  Source: [debugXML.c:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1285) · [debugXML.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9278adc48fe1e69e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L109212)

  Serialize an XML document to a `FILE`.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L109212):**

  ```lm2
  document\xml\libxml2\xmlDocDump(input_f input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2545)

  Source: [xmlsave.c:2534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2534) · [tree.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10457cc8f1ff0594).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L111970)

  Saving.

  **Call shape [`xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L111970):**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemory(input_cur input_mem input_size input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2484)

  Source: [xmlsave.c:2474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2474) · [tree.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_55568629a1123f38).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111954)

  Serialize an XML document to memory.

  **Call shape [`xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111954):**

  ```lm2
  document\xml\libxml2\xmlDocDumpFormatMemoryEnc(input_out_doc input_doc_txt_ptr input_doc_txt_len input_txt_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2427)

  Source: [xmlsave.c:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2406) · [tree.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1342)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b92e08624b4ddde3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L111920)

  Same as #xmlDocDumpFormatMemoryEnc with `encoding` set to NULL and `format` set to 0.

  **Call shape [`xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L111920):**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemory(input_cur input_mem input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2470)

  Source: [xmlsave.c:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2461) · [tree.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1333)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_222a2d00e72756f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111936)

  Same as #xmlDocDumpFormatMemoryEnc with `format` set to 0.

  **Call shape [`xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L111936):**

  ```lm2
  document\xml\libxml2\xmlDocDumpMemoryEnc(input_out_doc input_doc_txt_ptr input_doc_txt_len input_txt_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2498)

  Source: [xmlsave.c:2488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2488) · [tree.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1337)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5c48b4fa67bf984).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109267)

  Serialize an XML document to a `FILE`.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109267):**

  ```lm2
  document\xml\libxml2\xmlDocFormatDump(input_f input_cur input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2519)

  Source: [xmlsave.c:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2504) · [tree.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa5faef366f0e075).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L109281)

  Serialize an XML node to a `FILE`.

  **Call shape [`xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L109281):**

  ```lm2
  document\xml\libxml2\xmlElemDump(input_f input_doc input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2286)

  Source: [xmlsave.c:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2275) · [tree.h:1355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a9268995096e8c44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L117035)

  **Call shape [`xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L117035):**

  ```lm2
  document\xml\libxml2\xmlMemoryDump()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlmemory.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-342)

  Source: [xmlmemory.c:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlmemory.c#L338) · [xmlmemory.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d20656f54fc31940).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L111087)

  Serialize an XML node to an xmlBuffer.

  **Result:** the number of bytes written to the buffer or -1 in case of error

  **Call shape [`xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L111087):**

  ```lm2
  document\xml\libxml2\xmlNodeDump(input_buf input_doc input_cur input_level input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2195)

  Source: [xmlsave.c:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2175) · [tree.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1372)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1031107e374fdf2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L113641)

  Serialize an XML node to an output buffer.

  **Call shape [`xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L113641):**

  ```lm2
  document\xml\libxml2\xmlNodeDumpOutput(input_buf input_doc input_cur input_level input_format input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2332)

  Source: [xmlsave.c:2314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2314) · [tree.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1388)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e0753e9d235098bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L119825)

  Close a document saving context, i.e. make sure that all buffered input has been processed and free the context struct.

  **Result:** the number of bytes written or -1 in case of error.

  **Call shape [`xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L119825):**

  ```lm2
  document\xml\libxml2\xmlSaveClose(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2053)

  Source: [xmlsave.c:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2045) · [xmlsave.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c841f1c4e5deccbd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L115043)

  Serialize a document.

  **Result:** 0 on success or -1 in case of error.

  **Call shape [`xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L115043):**

  ```lm2
  document\xml\libxml2\xmlSaveDoc(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1958)

  Source: [xmlsave.c:1946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1946) · [xmlsave.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0860dfe99e9ce1f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L108811)

  Same as #xmlSaveFormatFileEnc with `encoding` set to NULL and `format` set to 0.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L108811):**

  ```lm2
  document\xml\libxml2\xmlSaveFile(input_filename input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2676)

  Source: [xmlsave.c:2667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2667) · [tree.h:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1359)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e417947c678b84e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108827)

  Same as #xmlSaveFormatFileEnc with `format` set to 0.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108827):**

  ```lm2
  document\xml\libxml2\xmlSaveFileEnc(input_filename input_cur input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2650)

  Source: [xmlsave.c:2641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2641) · [tree.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1402)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1f7221852e4dbe1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L113603)

  Same as #xmlSaveFormatFileTo with `format` set to 0.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L113603):**

  ```lm2
  document\xml\libxml2\xmlSaveFileTo(input_buf input_cur input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2560)

  Source: [xmlsave.c:2549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2549) · [tree.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8fcfc7bcf1b268e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L119844)

  Close a document saving context, i.e. make sure that all buffered input has been processed and free the context struct.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L119844):**

  ```lm2
  document\xml\libxml2\xmlSaveFinish(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2073)

  Source: [xmlsave.c:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2063) · [xmlsave.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9cbd0f4e2ef75c21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L119832)

  Flush a document saving context, i.e. make sure that all buffered input has been processed.

  **Result:** the number of bytes written or -1 in case of error.

  **Call shape [`xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L119832):**

  ```lm2
  document\xml\libxml2\xmlSaveFlush(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2038)

  Source: [xmlsave.c:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2030) · [xmlsave.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b2ad0aba5e8f3dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L108862)

  Same as #xmlSaveFormatFileEnc with `encoding` set to NULL.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L108862):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFile(input_filename input_cur input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2663)

  Source: [xmlsave.c:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2654) · [tree.h:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1362)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bed783019d5354bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108846)

  Serialize an XML document to a file using the given encoding. If `filename` is `"-"`, stdout is used. This is potentially insecure and might be changed in a future version.

  **Result:** the number of bytes written or -1 in case of error.

  **Call shape [`xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L108846):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileEnc(input_filename input_cur input_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2619)

  Source: [xmlsave.c:2600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2600) · [tree.h:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a8d941351233f38e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L113621)

  Serialize an XML document to an output buffer.

  **Result:** the number of bytes written or -1 in case of failure.

  **Call shape [`xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L113621):**

  ```lm2
  document\xml\libxml2\xmlSaveFormatFileTo(input_buf input_cur input_encoding input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2584)

  Source: [xmlsave.c:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2564) · [tree.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1383)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1e1acc8ab5f5dda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L115069)

  **Call shape [`xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L115069):**

  ```lm2
  document\xml\libxml2\xmlSaveSetAttrEscape(input_ctxt input_escape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2119)

  Source: [xmlsave.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_415120cae7ab856c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L115077)

  Set a custom escaping function to be used for text in element content.

  **Result:** 0 if successful or -1 in case of error.

  **Call shape [`xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L115077):**

  ```lm2
  document\xml\libxml2\xmlSaveSetEscape(input_ctxt input_escape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2102)

  Source: [xmlsave.c:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L2091) · [xmlsave.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_93d699c67bc6b0e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115029)

  Sets the indent string.

  **Result:** 0 on success, -1 if the string is NULL, empty or too long.

  **Call shape [`xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115029):**

  ```lm2
  document\xml\libxml2\xmlSaveSetIndentString(input_ctxt input_indent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-126)

  Source: [xmlsave.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L116) · [xmlsave.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_180810aff79fbe27).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L110928)

  Create a document saving context serializing to a buffer with the encoding and the options given.

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L110928):**

  ```lm2
  document\xml\libxml2\xmlSaveToBuffer(input_buffer input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1896)

  Source: [xmlsave.c:1879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1879) · [xmlsave.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8b07baa831618539).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L109055)

  Create a document saving context serializing to a file descriptor with the encoding and the options given.

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L109055):**

  ```lm2
  document\xml\libxml2\xmlSaveToFd(input_fd input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1831)

  Source: [xmlsave.c:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1815) · [xmlsave.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52656886fb11136a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L108401)

  Create a document saving context serializing to a filename with the encoding and the options given.

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L108401):**

  ```lm2
  document\xml\libxml2\xmlSaveToFilename(input_filename input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1862)

  Source: [xmlsave.c:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1846) · [xmlsave.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a38d72ab1a75df72).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L116919)

  Create a document saving context serializing to a file descriptor with the encoding and the options given

  **Result:** a new serialization context or NULL in case of error.

  **Call shape [`xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L116919):**

  ```lm2
  document\xml\libxml2\xmlSaveToIO(input_iowrite input_ioclose input_ioctx input_encoding input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1929)

  Source: [xmlsave.c:1911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1911) · [xmlsave.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37b5b089d6a2777c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L115057)

  Serialize a subtree starting.

  **Result:** 0 on success or -1 in case of error.

  **Call shape [`xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L115057):**

  ```lm2
  document\xml\libxml2\xmlSaveTree(input_ctxt input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlsave.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-1978)

  Source: [xmlsave.c:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlsave.c#L1968) · [xmlsave.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_261239023c73e34b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L120406)

  Save the URI as an escaped string

  **Result:** a new string (to be deallocated by caller)

  **Call shape [`xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L120406):**

  ```lm2
  document\xml\libxml2\xmlSaveUri(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [uri.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1095)

  Source: [uri.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/uri.c#L1088) · [uri.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb287e5237da073a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Output buffers and handlers

| Arguments | Meaning and use |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | An XML output buffer, encoding converter and text; escaping/func controls special-character handling, and compression selects file-output compression level. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L118403)

  Create a buffered parser output

  **Result:** the new parser output or NULL

  **Call shape [`xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L118403):**

  ```lm2
  document\xml\libxml2\xmlAllocOutputBuffer(input_encoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1367)

  Source: [xmlIO.c:1358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1358) · [xmlIO.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73b04a39def6ae26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117250)

  Interfaces for output

  **Call shape [`xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117250):**

  ```lm2
  document\xml\libxml2\xmlCleanupOutputCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlIO.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2916)

  Source: [xmlIO.c:2911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2911) · [xmlIO.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f4e97c1d4329d480).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L119091)

  flushes and close the output I/O channel and free up all the associated resources

  **Result:** the number of byte written or a negative xmlParserErrors
  code in case of error.

  **Call shape [`xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L119091):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferClose(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1442)

  Source: [xmlIO.c:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1433) · [xmlIO.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_db934eeb98f96844).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L111052)

  Create a buffered output for the progressive saving to a xmlBuffer

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L111052):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateBuffer(input_buffer input_encoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1805)

  Source: [xmlIO.c:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1795) · [xmlIO.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f75335fb3259095).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109069)

  Create a buffered output for the progressive saving to a file descriptor

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L109069):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFd(input_fd input_encoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2072)

  Source: [xmlIO.c:2061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2061) · [xmlIO.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fded63219b9b0f2c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109198)

  Create a buffered output for the progressive saving to a `FILE *` buffered C I/O.

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L109198):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFile(input_file input_encoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1778)

  Source: [xmlIO.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1767) · [xmlIO.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d854bcf78f18bcfe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108797)

  **Call shape [`xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108797):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilename(input_URI input_encoder input_compression)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1726)

  Source: [xmlIO.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_34743bbdecfaf56c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121373)

  Registers a callback for URI output file handling

  **Result:** the old value of the registration function

  **Call shape [`xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121373):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateFilenameDefault(input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2196)

  Source: [xmlIO.c:2189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2189) · [xmlIO.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ea57ec8c5cc7171).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116937)

  Create a buffered output for the progressive saving to an I/O handler

  **Result:** the new parser output or NULL

  **Call shape [`xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L116937):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferCreateIO(input_iowrite input_ioclose input_ioctx input_encoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2145)

  Source: [xmlIO.c:2132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2132) · [xmlIO.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ca4fc0a24c76870).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L119098)

  flushes the output I/O channel

  **Result:** the number of byte written or -1 in case of error.

  **Call shape [`xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L119098):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferFlush(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2647)

  Source: [xmlIO.c:2640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2640) · [xmlIO.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_13b82fdb17174b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L119109)

  Couple of APIs to get the output without digging into the buffers

  **Result:** a pointer to the data or NULL in case of error

  **Call shape [`xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L119109):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetContent(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1826)

  Source: [xmlIO.c:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1819) · [xmlIO.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36fa4478a7f839b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L119131)

  Gives the length of the data currently held in the output buffer

  **Result:** 0 in case or error or no data is held, the size otherwise

  **Call shape [`xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L119131):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferGetSize(input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1843)

  Source: [xmlIO.c:1836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L1836) · [xmlIO.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b0acfb2bbc0c99d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L113569)

  Write the content of the array in the output I/O buffer This routine handle the I18N transcoding from internal UTF-8 The buffer is lossless, i.e. will store in case of partial or delayed writes.

  **Result:** the number of chars immediately written, or -1
  in case of error.

  **Call shape [`xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L113569):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWrite(input_out input_len input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2395)

  Source: [xmlIO.c:2382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2382) · [xmlIO.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f6d0793594d4e3a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L113587)

  Write the content of the string in the output I/O buffer This routine escapes the characters and then handle the I18N transcoding from internal UTF-8 The buffer is lossless, i.e. will store in case of partial or delayed writes.

  **Result:** the number of chars immediately written, or -1
  in case of error.

  **Call shape [`xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L113587):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteEscape(input_out input_str input_escaping)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2500)

  Source: [xmlIO.c:2486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2486) · [xmlIO.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d4fc24572133ff98).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L113552)

  Write the content of the string in the output I/O buffer This routine handle the I18N transcoding from internal UTF-8 The buffer is lossless, i.e. will store in case of partial or delayed writes.

  **Result:** the number of chars immediately written, or -1
  in case of error.

  **Call shape [`xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L113552):**

  ```lm2
  document\xml\libxml2\xmlOutputBufferWriteString(input_out input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2572)

  Source: [xmlIO.c:2560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2560) · [xmlIO.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8817d99457424eef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117109)

  Remove the top output callbacks from the output stack. This includes the compiled-in I/O.

  **Result:** the number of output callback registered or -1 in case of error.

  **Call shape [`xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117109):**

  ```lm2
  document\xml\libxml2\xmlPopOutputCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlIO.c:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2899)

  Source: [xmlIO.c:2892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2892) · [xmlIO.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_597b58c48751e0e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117286)

  Registers the default compiled-in I/O handlers.

  **Call shape [`xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117286):**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultOutputCallbacks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xmlIO.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2888)

  Source: [xmlIO.c:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2884) · [xmlIO.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5c6005aa2e9838ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116899)

  Register a new set of I/O callback for handling output.

  **Result:** the registered handler number or -1 in case of error

  **Call shape [`xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116899):**

  ```lm2
  document\xml\libxml2\xmlRegisterOutputCallbacks(input_matchFunc input_openFunc input_writeFunc input_closeFunc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlIO.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2869)

  Source: [xmlIO.c:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlIO.c#L2859) · [xmlIO.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d4f6ddc2648ac69f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L108234)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L108234):**

  ```lm2
  document\xml\libxml2\xmlThrDefIndentTreeOutput(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-936)

  Source: [globals.c:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L927) · [xmlsave.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0364f717beb39877).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121384)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L121384):**

  ```lm2
  document\xml\libxml2\xmlThrDefOutputBufferCreateFilenameDefault(input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1143)

  Source: [globals.c:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1133) · [xmlIO.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c482a96539f60f02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L108267)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L108267):**

  ```lm2
  document\xml\libxml2\xmlThrDefSaveNoEmptyTags(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-970)

  Source: [globals.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L962) · [xmlsave.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_618b0caaca492424).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L108059)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L108059):**

  ```lm2
  document\xml\libxml2\xmlThrDefTreeIndentString(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-953)

  Source: [globals.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L945) · [xmlsave.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d5698732d6328ba6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
