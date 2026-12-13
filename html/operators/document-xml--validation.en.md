# DTD and document validation

DTD and document validation — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107358) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-validation"></a>
## DTD and document validation

A DTD declares elements, attributes and entities. Validation compares a document with those declarations; DTD writer functions produce declaration text rather than validate a document.

### Writing DTD declarations

| Arguments | Meaning and use |
| --- | --- |
| `writer` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `pubid`, `sysid`, `content` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer and declaration format; pe selects a parameter entity, ndataid identifies an external unparsed entity’s notation, and subset supplies DTD text. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L120120)

  End an xml DTD.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L120120):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTD(input_writer)
  ```

  <a id="worked-capi_6bfb57516dce31b2"></a>
  **LMX example · `xmlTextWriterEndDTD`**

  Compare the result of `xmlTextWriterEndDTD` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\xml\libxml2\xmlTextWriterEndDTD(writer)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [xmlwriter.c:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2855)

  Source: [xmlwriter.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2848) · [xmlwriter.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-308) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6bfb57516dce31b2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L120127)

  End an xml DTD attribute list.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L120127):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDAttlist(input_writer)
  ```

  **C implementation:** [xmlwriter.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3344)

  Source: [xmlwriter.c:3337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3337) · [xmlwriter.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-375) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a61c66b5c43f7542).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L120134)

  End an xml DTD element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L120134):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDElement(input_writer)
  ```

  **C implementation:** [xmlwriter.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3117)

  Source: [xmlwriter.c:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3110) · [xmlwriter.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-345) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_026b7e57b1db7507).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L120141)

  End an xml DTD entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L120141):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDEntity(input_writer)
  ```

  **C implementation:** [xmlwriter.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3585)

  Source: [xmlwriter.c:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3578) · [xmlwriter.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-405) · [LMX adapter: document.lm2:120085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5df57ce24fac0a23).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L115995)

  DTD

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L115995):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTD(input_writer input_name input_pubid input_sysid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml DTD.

  </details>

  **C implementation:** [xmlwriter.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2720)

  Source: [xmlwriter.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2710) · [xmlwriter.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-300) · [LMX adapter: document.lm2:115984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9c8bd681fe778d17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115705)

  DTD attribute list definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115705):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDAttlist(input_writer input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml DTD ATTLIST.

  </details>

  **C implementation:** [xmlwriter.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3259)

  Source: [xmlwriter.c:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3251) · [xmlwriter.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-369) · [LMX adapter: document.lm2:115688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115688)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_158b5d4c447ff4a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115713)

  DTD element definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115713):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDElement(input_writer input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml DTD element.

  </details>

  **C implementation:** [xmlwriter.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3032)

  Source: [xmlwriter.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3024) · [xmlwriter.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-339) · [LMX adapter: document.lm2:115688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115688)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d9cd1b14cc5b1c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115570)

  DTD entity definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115570):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDEntity(input_writer input_pe input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start an xml DTD ATTLIST.

  </details>

  **C implementation:** [xmlwriter.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3487)

  Source: [xmlwriter.c:3478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3478) · [xmlwriter.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-399) · [LMX adapter: document.lm2:115559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115559)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_da31f2a133cb9acf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L115952)

  Write a DTD.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L115952):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTD(input_writer input_name input_pubid input_sysid input_subset)
  ```

  **C implementation:** [xmlwriter.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2997)

  Source: [xmlwriter.c:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2986) · [xmlwriter.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-328) · [LMX adapter: document.lm2:115940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115940)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_718acdb1b7d1f13c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115852)

  Write a DTD ATTLIST.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115852):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDAttlist(input_writer input_name input_content)
  ```

  **C implementation:** [xmlwriter.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3450)

  Source: [xmlwriter.c:3441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3441) · [xmlwriter.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-392) · [LMX adapter: document.lm2:115833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fe6d907f2dcf766).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115861)

  Write a DTD element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115861):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDElement(input_writer input_name input_content)
  ```

  **C implementation:** [xmlwriter.c:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3223)

  Source: [xmlwriter.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3214) · [xmlwriter.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-362) · [LMX adapter: document.lm2:115833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3a048fa0eb5007e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115627)

  Write a DTD entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115627):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDEntity(input_writer input_pe input_name input_pubid input_sysid input_ndataid input_content)
  ```

  **C implementation:** [xmlwriter.c:3707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3707)

  Source: [xmlwriter.c:3694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3694) · [xmlwriter.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-443) · [LMX adapter: document.lm2:115612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115612)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df084bc4133e66ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115646)

  Write a DTD external entity. The entity must have been started with #xmlTextWriterStartDTDEntity

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115646):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntity(input_writer input_pe input_name input_pubid input_sysid input_ndataid)
  ```

  **C implementation:** [xmlwriter.c:3780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3780)

  Source: [xmlwriter.c:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3768) · [xmlwriter.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-430) · [LMX adapter: document.lm2:115632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115632)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f3a93dcb4c4b2463).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L116045)

  Write the contents of a DTD external entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L116045):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntityContents(input_writer input_pubid input_sysid input_ndataid)
  ```

  **C implementation:** [xmlwriter.c:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3826)

  Source: [xmlwriter.c:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3816) · [xmlwriter.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-437) · [LMX adapter: document.lm2:116034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16b402ee722004bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115607)

  Write a DTD internal entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115607):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDInternalEntity(input_writer input_pe input_name input_content)
  ```

  **C implementation:** [xmlwriter.c:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3738)

  Source: [xmlwriter.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3728) · [xmlwriter.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-425) · [LMX adapter: document.lm2:115595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5b80508aa1d4120a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L116005)

  DTD notation definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L116005):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDNotation(input_writer input_name input_pubid input_sysid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a DTD entity.

  </details>

  **C implementation:** [xmlwriter.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3956)

  Source: [xmlwriter.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3946) · [xmlwriter.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-455) · [LMX adapter: document.lm2:115984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5ed4629630027322).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a55fb169581992f)

  DTD conveniency functions

  **Call form `xmlTextWriterWriteFormatDTD`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2935)

  Source: [xmlwriter.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-310) · [LMX description: scientific_formats_libxml2.lmx:1423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1423) · [xmlwriter.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-314) · [LMX description: scientific_formats_libxml2.lmx:1423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1423)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a55fb169581992f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_003209f3e09701ac)

  DTD attribute list definition conveniency functions

  **Call form `xmlTextWriterWriteFormatDTDAttlist`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3396)

  Source: [xmlwriter.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-378) · [LMX description: scientific_formats_libxml2.lmx:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1424) · [xmlwriter.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-382) · [LMX description: scientific_formats_libxml2.lmx:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1424)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_003209f3e09701ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_995ce271d0a52e1e)

  DTD element definition conveniency functions

  **Call form `xmlTextWriterWriteFormatDTDElement`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3169)

  Source: [xmlwriter.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-348) · [LMX description: scientific_formats_libxml2.lmx:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1425) · [xmlwriter.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-352) · [LMX description: scientific_formats_libxml2.lmx:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1425)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_995ce271d0a52e1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd4c6b18ab159777)

  DTD entity definition conveniency functions

  **Call form `xmlTextWriterWriteFormatDTDInternalEntity`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3644)

  Source: [xmlwriter.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-408) · [LMX description: scientific_formats_libxml2.lmx:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1426) · [xmlwriter.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-412) · [LMX description: scientific_formats_libxml2.lmx:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1426)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd4c6b18ab159777).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L115904)

  Write a DTD with a formatted markup declarations part.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L115904):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTD(input_writer input_name input_pubid input_sysid input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2964)

  Source: [xmlwriter.c:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2952) · [xmlwriter.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-321) · [LMX adapter: document.lm2:115889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115889)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dcc8d03ee95773e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115775)

  Write a formatted DTD ATTLIST.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115775):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDAttlist(input_writer input_name input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3421)

  Source: [xmlwriter.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3411) · [xmlwriter.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-387) · [LMX adapter: document.lm2:115752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4fe618a16f0a6b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115785)

  Write a formatted DTD element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115785):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDElement(input_writer input_name input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:3194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3194)

  Source: [xmlwriter.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3184) · [xmlwriter.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-357) · [LMX adapter: document.lm2:115752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c92e99246467268a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115590)

  Write a formatted DTD internal entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115590):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDInternalEntity(input_writer input_pe input_name input_format input_argptr)
  ```

  **C implementation:** [xmlwriter.c:3672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3672)

  Source: [xmlwriter.c:3661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3661) · [xmlwriter.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlwriter.h&lang=en#line-418) · [LMX adapter: document.lm2:115575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06b48d75e9902be9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Validating documents and values

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | A document, node or text value/length to validate and its DTD/Relax NG/XSD model. QName/namespace identifies the element under validation. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L119391)

  **Result:** the validation context.

  **Call shape [`xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L119391):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetValidCtxt(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:3295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3295)

  Source: [parserInternals.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3288) · [parser.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1936) · [LMX adapter: document.lm2:119385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119385)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2ec2ebaa42c89d1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L114108)

  Validate a document.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L114108):**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDocument(input_ctxt input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like #xmlValidateDocument but uses the parser context's error handler.

  Option XML_PARSE_DTDLOAD should be enabled in the parser context
  to make external entities work.

  since: 2.14.0

  </details>

  **C implementation:** [valid.c:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6380)

  Source: [valid.c:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6365) · [parser.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1530) · [LMX adapter: document.lm2:114099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b217c1560f490885).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L114124)

  Validate a document against a DTD.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L114124):**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDtd(input_ctxt input_doc input_dtd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like #xmlValidateDtd but uses the parser context's error handler.

  since: 2.14.0

  </details>

  **C implementation:** [valid.c:6118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6118)

  Source: [valid.c:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6105) · [parser.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1533) · [LMX adapter: document.lm2:114113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9504dafc05a868de).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L120230)

  Free a validation context structure.

  **Call shape [`xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L120230):**

  ```lm2
  document\xml\libxml2\xmlFreeValidCtxt(input_arg1)
  ```

  **C implementation:** [valid.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-683)

  Source: [valid.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-677) · [valid.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-288) · [LMX adapter: document.lm2:120225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120225)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9663ba690f3ce2e9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L120308)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L120308):**

  ```lm2
  document\xml\libxml2\xmlIsBaseChar(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsBaseChar_ch or #xmlIsBaseCharQ.

  </details>

  **C implementation:** [chvalid.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-87)

  Source: [chvalid.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-80) · [chvalid.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-192) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a660bfa071fdc92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L120314)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L120314):**

  ```lm2
  document\xml\libxml2\xmlIsBlank(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsBlank_ch or #xmlIsBlankQ.

  </details>

  **C implementation:** [chvalid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-99)

  Source: [chvalid.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-92) · [chvalid.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-195) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_66ca1f3c23b7103c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L120320)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L120320):**

  ```lm2
  document\xml\libxml2\xmlIsChar(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsChar_ch or #xmlIsCharQ.

  </details>

  **C implementation:** [chvalid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-111)

  Source: [chvalid.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-104) · [chvalid.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-198) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_546903b7b98feb45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L120326)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L120326):**

  ```lm2
  document\xml\libxml2\xmlIsCombining(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsCombiningQ.

  </details>

  **C implementation:** [chvalid.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-123)

  Source: [chvalid.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-116) · [chvalid.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-201) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b78bfcc1fa497252).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L120332)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L120332):**

  ```lm2
  document\xml\libxml2\xmlIsDigit(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsDigit_ch or #xmlIsDigitQ.

  </details>

  **C implementation:** [chvalid.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-135)

  Source: [chvalid.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-128) · [chvalid.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-204) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf9aa9c3346a9041).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L120338)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L120338):**

  ```lm2
  document\xml\libxml2\xmlIsExtender(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsExtender_ch or #xmlIsExtenderQ.

  </details>

  **C implementation:** [chvalid.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-147)

  Source: [chvalid.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-140) · [chvalid.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-207) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae6146a8c138b3f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L112177)

  Determine whether an attribute is of type ID. In case we have DTD(s) then this is done if DTD loading has been requested. In case of HTML documents parsed with the HTML parser, ID detection is done systematically.

  **Result:** 0 or 1 depending on the lookup result or -1 if a memory
  allocation failed.

  **Call shape [`xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L112177):**

  ```lm2
  document\xml\libxml2\xmlIsID(input_doc input_elem input_attr)
  ```

  **C implementation:** [valid.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2326)

  Source: [valid.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2313) · [valid.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-249) · [LMX adapter: document.lm2:112165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_63fafcd16ed9c0b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L120344)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L120344):**

  ```lm2
  document\xml\libxml2\xmlIsIdeographic(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsIdeographicQ.

  </details>

  **C implementation:** [chvalid.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-159)

  Source: [chvalid.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-152) · [chvalid.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-210) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_644171fc08bb8b74).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L111640)

  Search in the DTDs whether an element accepts mixed content or ANY (basically if it is supposed to accept text children).

  **Result:** 0 if no, 1 if yes, and -1 if no element description
  is available.

  **Call shape [`xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L111640):**

  ```lm2
  document\xml\libxml2\xmlIsMixedElement(input_doc input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3031)

  Source: [valid.c:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3018) · [valid.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-374) · [LMX adapter: document.lm2:111630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111630)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d52c3619d8d23a13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L120350)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L120350):**

  ```lm2
  document\xml\libxml2\xmlIsPubidChar(input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlIsPubidChar_ch or #xmlIsPubidCharQ.

  </details>

  **C implementation:** [chvalid.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-171)

  Source: [chvalid.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-164) · [chvalid.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-213) · [LMX adapter: document.lm2:120302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120302)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_977e5959e439679b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L112161)

  Determine whether an attribute is of type Ref. In case we have DTD(s) then this is simple, otherwise we use an heuristic: name Ref (upper or lowercase).

  **Result:** 0 or 1 depending on the lookup result.

  **Call shape [`xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L112161):**

  ```lm2
  document\xml\libxml2\xmlIsRef(input_doc input_elem input_attr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use. This function will be removed from the
  public API.

  </details>

  **C implementation:** [valid.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2658)

  Source: [valid.c:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2644) · [valid.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-268) · [LMX adapter: document.lm2:112149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112149)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a4c3d2b329b3b8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L117049)

  Allocate/Release Validation Contexts

  **Result:** the new validation context or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L117049):**

  ```lm2
  document\xml\libxml2\xmlNewValidCtxt()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocate a validation context structure.

  </details>

  **C implementation:** [valid.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-664)

  Source: [valid.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-658) · [valid.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-284) · [LMX adapter: document.lm2:117042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117042)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_74805546136987d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L115006)

  Use RelaxNG schema to validate the document as it is processed. Activation is only possible before the first Read(). If `rng` is NULL, then RelaxNG schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L115006):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidate(input_reader input_rng)
  ```

  **C implementation:** [xmlreader.c:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4364)

  Source: [xmlreader.c:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4353) · [xmlreader.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-301) · [LMX adapter: document.lm2:114996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a8b8c49d21d9449f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115327)

  Use RelaxNG schema context to validate the document as it is processed. Activation is only possible before the first Read(). If `ctxt` is NULL, then RelaxNG schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115327):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidateCtxt(input_reader input_ctxt input_options)
  ```

  **C implementation:** [xmlreader.c:4346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4346)

  Source: [xmlreader.c:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4334) · [xmlreader.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-304) · [LMX adapter: document.lm2:115315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115315)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_297e212b4f9b914c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L115020)

  Use W3C XSD schema to validate the document as it is processed. Activation is only possible before the first Read(). If `xsd` is NULL, then XML Schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L115020):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidate(input_reader input_xsd)
  ```

  **C implementation:** [xmlreader.c:4327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4327)

  Source: [xmlreader.c:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4316) · [xmlreader.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-314) · [LMX adapter: document.lm2:115010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115010)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c1147984bfecf67c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115360)

  Use W3C XSD schema context to validate the document as it is processed. Activation is only possible before the first Read(). If `ctxt` is NULL, then XML Schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115360):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidateCtxt(input_reader input_ctxt input_options)
  ```

  **C implementation:** [xmlreader.c:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4309)

  Source: [xmlreader.c:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4297) · [xmlreader.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-317) · [LMX adapter: document.lm2:115348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddbfcca0964dfb19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116334)

  Performs the validation-related extra step of the normalization of attribute values:

  **Result:** a new normalized string if normalization is needed, NULL
  otherwise. The caller must free the returned value.

  **Call shape [`xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116334):**

  ```lm2
  document\xml\libxml2\xmlValidCtxtNormalizeAttributeValue(input_ctxt input_doc input_elem input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  If the declared value is not CDATA, then the XML processor must further
  process the normalized attribute value by discarding any leading and
  trailing space (\#x20) characters, and by replacing sequences of space
  (\#x20) characters by single space (\#x20) character.

  Also  check VC: Standalone Document Declaration in P32, and update
  `ctxt->valid` accordingly

  </details>

  **C implementation:** [valid.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3483)

  Source: [valid.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3459) · [valid.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-307) · [LMX adapter: document.lm2:116319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116319)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd8c1c7c57d3606e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116200)

  Try to validate a single attribute definition. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116200):**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeDecl(input_ctxt input_doc input_attr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  - [ VC: Attribute Default Legal ]
  - [ VC: Enumeration ]
  - [ VC: ID Attribute Default ]

  The ID/IDREF uniqueness and matching are done separately.

  </details>

  **C implementation:** [valid.c:3640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3640)

  Source: [valid.c:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3620) · [valid.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-314) · [LMX adapter: document.lm2:116188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ff46f37155dadb7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116554)

  Validate that the given attribute value matches the proper production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116554):**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeValue(input_type input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [ VC: ID ]
  Values of type ID must match the Name production....

  [ VC: IDREF ]
  Values of type IDREF must match the Name production, and values
  of type IDREFS must match Names ...

  [ VC: Entity Name ]
  Values of type ENTITY must match the Name production, values
  of type ENTITIES must match Names ...

  [ VC: Name Token ]
  Values of type NMTOKEN must match the Nmtoken production; values
  of type NMTOKENS must match Nmtokens.

  </details>

  **C implementation:** [valid.c:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3334)

  Source: [valid.c:3309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3309) · [valid.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-319) · [LMX adapter: document.lm2:116545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_797deeff265b4d61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L116132)

  Try to validate the document instance.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L116132):**

  ```lm2
  document\xml\libxml2\xmlValidateDocument(input_ctxt input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function can't report malloc or other failures.
  Use #xmlCtxtValidateDocument.

  Performs the all the checks described by the XML Rec,
  i.e. validates the internal and external subset (if present)
  and validates the document tree.

  </details>

  **C implementation:** [valid.c:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6361)

  Source: [valid.c:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6346) · [valid.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-335) · [LMX adapter: document.lm2:116123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d381f041796c030c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L116103)

  Performs the final step of document validation once all the incremental validation steps have been completed.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L116103):**

  ```lm2
  document\xml\libxml2\xmlValidateDocumentFinal(input_ctxt input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  Performs the following checks described by the XML Rec:

  - Check all the IDREF/IDREFS attributes definition for validity.

  </details>

  **C implementation:** [valid.c:6004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6004)

  Source: [valid.c:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5988) · [valid.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-363) · [LMX adapter: document.lm2:116094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_288ec1be5dfaddb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L116216)

  Try to validate the document against the DTD instance.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L116216):**

  ```lm2
  document\xml\libxml2\xmlValidateDtd(input_ctxt input_doc input_dtd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the internal subset (if present) is de-coupled
  (i.e. not used), which could cause problems if ID or IDREF
  attributes are present.

  </details>

  **C implementation:** [valid.c:6061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6061)

  Source: [valid.c:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6047) · [valid.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-327) · [LMX adapter: document.lm2:116205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb5688a264e7da97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L116111)

  Performs the final validation steps of DTD content once all the subsets have been parsed.

  **Result:** 1 if valid or 0 if invalid and -1 if not well-formed.

  **Call shape [`xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L116111):**

  ```lm2
  document\xml\libxml2\xmlValidateDtdFinal(input_ctxt input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  Performs the following checks described by the XML Rec:

  - check that ENTITY and ENTITIES type attributes default or
  possible values matches one of the defined entities.
  - check that NOTATION type attributes default or
  possible values matches one of the defined notations.

  </details>

  **C implementation:** [valid.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6223)

  Source: [valid.c:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6204) · [valid.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-332) · [LMX adapter: document.lm2:116094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f49028a4af8ad6f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L116265)

  Try to validate the subtree under an element.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L116265):**

  ```lm2
  document\xml\libxml2\xmlValidateElement(input_ctxt input_doc input_elem)
  ```

  **C implementation:** [valid.c:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5809)

  Source: [valid.c:5799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5799) · [valid.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-338) · [LMX adapter: document.lm2:116254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116254)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cc1ecf5eaa3aed25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116233)

  Try to validate a single element definition. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116233):**

  ```lm2
  document\xml\libxml2\xmlValidateElementDecl(input_ctxt input_doc input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  - [ VC: One ID per Element Type ]
  - [ VC: No Duplicate Types ]
  - [ VC: Unique Element Type Declaration ]

  </details>

  **C implementation:** [valid.c:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3768)

  Source: [valid.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3750) · [valid.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-296) · [LMX adapter: document.lm2:116221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08a57dc09b51598d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L109963)

  Some helper functions

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L109963):**

  ```lm2
  document\xml\libxml2\xmlValidateNCName(input_value input_space)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check that a value conforms to the lexical space of NCName

  </details>

  **C implementation:** [tree.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-355)

  Source: [tree.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-346) · [tree.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-939) · [LMX adapter: document.lm2:109954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109954)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6dff3e929aeedc61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L109971)

  Check that a value conforms to the lexical space of NMToken

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L109971):**

  ```lm2
  document\xml\libxml2\xmlValidateNMToken(input_value input_space)
  ```

  **C implementation:** [tree.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-468)

  Source: [tree.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-459) · [tree.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-953) · [LMX adapter: document.lm2:109954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109954)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_98484020db25d502).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L109979)

  Check that a value conforms to the lexical space of Name

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L109979):**

  ```lm2
  document\xml\libxml2\xmlValidateName(input_value input_space)
  ```

  **C implementation:** [tree.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-433)

  Source: [tree.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-424) · [tree.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-950) · [LMX adapter: document.lm2:109954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109954)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aefecff9b0ae97b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L117847)

  Validate that the given value matches the Name production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L117847):**

  ```lm2
  document\xml\libxml2\xmlValidateNameValue(input_value)
  ```

  <a id="worked-capi_03844ef054e50807"></a>
  **LMX example · `xmlValidateNameValue`**

  Compare the result of `xmlValidateNameValue` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\xml\libxml2\xmlValidateNameValue(givenValue)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [valid.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3112)

  Source: [valid.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3104) · [valid.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-411) · [LMX adapter: document.lm2:117833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_03844ef054e50807).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L117854)

  Validate that the given value matches the Names production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L117854):**

  ```lm2
  document\xml\libxml2\xmlValidateNamesValue(input_value)
  ```

  **C implementation:** [valid.c:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3157)

  Source: [valid.c:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3149) · [valid.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-413) · [LMX adapter: document.lm2:117833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4343db7ce5d44817).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L117861)

  Validate that the given value matches the Nmtoken production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L117861):**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokenValue(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  [ VC: Name Token ]

  </details>

  **C implementation:** [valid.c:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3190)

  Source: [valid.c:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3180) · [valid.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-415) · [LMX adapter: document.lm2:117833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fddbddf739579c24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L117868)

  Validate that the given value matches the Nmtokens production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L117868):**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokensValue(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  [ VC: Name Token ]

  </details>

  **C implementation:** [valid.c:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3246)

  Source: [valid.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3236) · [valid.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-417) · [LMX adapter: document.lm2:117833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6cf43b6327e21f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116369)

  **Call shape [`xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116369):**

  ```lm2
  document\xml\libxml2\xmlValidateNotationDecl(input_ctxt input_doc input_nota)
  ```

  **C implementation:** [valid.c:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3265)

  Source: [valid.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-323) · [LMX adapter: document.lm2:116360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5f670b24fae27ee9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L116148)

  Validate that the given name match a notation declaration. [ VC: Notation Declared ]

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L116148):**

  ```lm2
  document\xml\libxml2\xmlValidateNotationUse(input_ctxt input_doc input_notationName)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2998)

  Source: [valid.c:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2985) · [valid.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-367) · [LMX adapter: document.lm2:116137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116137)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4efc2377ccfd03b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L116355)

  Try to validate a single attribute for an element. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L116355):**

  ```lm2
  document\xml\libxml2\xmlValidateOneAttribute(input_ctxt input_doc input_elem input_attr input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  - [ VC: Attribute Value Type ]
  - [ VC: Fixed Attribute Default ]
  - [ VC: Entity Name ]
  - [ VC: Name Token ]
  - [ VC: ID ]
  - [ VC: IDREF ]
  - [ VC: Entity Name ]
  - [ VC: Notation Attributes ]

  ID/IDREF uniqueness and matching are handled separately.

  </details>

  **C implementation:** [valid.c:3895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3895)

  Source: [valid.c:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3868) · [valid.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-348) · [LMX adapter: document.lm2:116339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116339)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_536ee64d58f86173).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L116250)

  Try to validate a single element and its attributes. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L116250):**

  ```lm2
  document\xml\libxml2\xmlValidateOneElement(input_ctxt input_doc input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  - [ VC: Element Valid ]
  - [ VC: Required Attribute ]

  Then calls #xmlValidateOneAttribute for each attribute present.

  ID/IDREF checks are handled separately.

  </details>

  **C implementation:** [valid.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5457)

  Source: [valid.c:5436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5436) · [valid.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-343) · [LMX adapter: document.lm2:116238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116238)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_611084e0ec20e5ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L116314)

  Try to validate a single namespace declaration for an element. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L116314):**

  ```lm2
  document\xml\libxml2\xmlValidateOneNamespace(input_ctxt input_doc input_elem input_prefix input_ns input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  - [ VC: Attribute Value Type ]
  - [ VC: Fixed Attribute Default ]
  - [ VC: Entity Name ]
  - [ VC: Name Token ]
  - [ VC: ID ]
  - [ VC: IDREF ]
  - [ VC: Entity Name ]
  - [ VC: Notation Attributes ]

  ID/IDREF uniqueness and matching are handled separately.

  </details>

  **C implementation:** [valid.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-4066)

  Source: [valid.c:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-4038) · [valid.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-355) · [LMX adapter: document.lm2:116296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_67f2dc13b0c54c47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L116281)

  **Call shape [`xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L116281):**

  ```lm2
  document\xml\libxml2\xmlValidatePopElement(input_ctxt input_doc input_elem input_qname)
  ```

  **C implementation:** [valid.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5390)

  Source: [valid.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-441) · [LMX adapter: document.lm2:116270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ef6d032787434a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L116089)

  Check the CData parsed for validation in the current stack.

  **Result:** 1 if no validation problem was found or 0 otherwise.

  **Call shape [`xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L116089):**

  ```lm2
  document\xml\libxml2\xmlValidatePushCData(input_ctxt input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:5318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5318)

  Source: [valid.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5307) · [valid.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-436) · [LMX adapter: document.lm2:116078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116078)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_845b73372ab2b7ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L116291)

  Push a new element start on the validation stack.

  **Result:** 1 if no validation problem was found or 0 otherwise.

  **Call shape [`xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L116291):**

  ```lm2
  document\xml\libxml2\xmlValidatePushElement(input_ctxt input_doc input_elem input_qname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5221)

  Source: [valid.c:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5209) · [valid.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-430) · [LMX adapter: document.lm2:116270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9c6ebabe7da6e363).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L109987)

  Check that a value conforms to the lexical space of QName

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L109987):**

  ```lm2
  document\xml\libxml2\xmlValidateQName(input_value input_space)
  ```

  **C implementation:** [tree.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-390)

  Source: [tree.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-381) · [tree.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-947) · [LMX adapter: document.lm2:109954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109954)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e842b43d81287ebd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L116119)

  Try to validate the root element. Performs the following check as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L116119):**

  ```lm2
  document\xml\libxml2\xmlValidateRoot(input_ctxt input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  - [ VC: Root Element Type ]

  It doesn't try to recurse or apply other checks to the element.

  </details>

  **C implementation:** [valid.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5747)

  Source: [valid.c:5730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5730) · [valid.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-292) · [LMX adapter: document.lm2:116094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1414c6919e479786).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Declarations, IDs and references

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116395)

  Attribute

  **Result:** the attribute decl or NULL on error.

  **Call shape [`xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116395):**

  ```lm2
  document\xml\libxml2\xmlAddAttributeDecl(input_ctxt input_dtd input_elem input_name input_ns input_type input_def input_defaultValue input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register a new attribute declaration.

  </details>

  **C implementation:** [valid.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1568)

  Source: [valid.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1553) · [valid.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-206) · [LMX adapter: document.lm2:116374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91fb2a9233db601a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111731)

  Add a new entity to the document's external subset.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111731):**

  ```lm2
  document\xml\libxml2\xmlAddDtdEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  #xmlAddEntity offers better error handling.

  </details>

  **C implementation:** [entities.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-347)

  Source: [entities.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-333) · [entities.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-120) · [LMX adapter: document.lm2:111704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111704)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5d421e366c4a2670).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116433)

  Element

  **Result:** the entity or NULL on error.

  **Call shape [`xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116433):**

  ```lm2
  document\xml\libxml2\xmlAddElementDecl(input_ctxt input_dtd input_name input_type input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register a new element declaration.

  </details>

  **C implementation:** [valid.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1103)

  Source: [valid.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1092) · [valid.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-171) · [LMX adapter: document.lm2:116418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116418)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1972206efd2a2ca0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L116183)

  Add an attribute to the docment's ID table.

  **Result:** the new xmlID or NULL on error.

  **Call shape [`xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L116183):**

  ```lm2
  document\xml\libxml2\xmlAddID(input_ctxt input_doc input_value input_attr)
  ```

  **C implementation:** [valid.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2273)

  Source: [valid.c:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2263) · [valid.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-239) · [LMX adapter: document.lm2:116170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116170)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bc6c5b4eab203ae8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L110550)

  IDs

  **Result:** 1 on success, 0 if the ID already exists, -1 if a memory
  allocation fails.

  **Call shape [`xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L110550):**

  ```lm2
  document\xml\libxml2\xmlAddIDSafe(input_attr input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add an attribute to the docment's ID table.

  since: 2.13.0

  </details>

  **C implementation:** [valid.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2259)

  Source: [valid.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2248) · [valid.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-234) · [LMX adapter: document.lm2:110541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110541)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ec29c264d270ac1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116413)

  Notation

  **Result:** the notation or NULL on error.

  **Call shape [`xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116413):**

  ```lm2
  document\xml\libxml2\xmlAddNotationDecl(input_ctxt input_dtd input_name input_publicId input_systemId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register a new notation declaration.

  </details>

  **C implementation:** [valid.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1925)

  Source: [valid.c:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1914) · [valid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-109) · [LMX adapter: document.lm2:116400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116400)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8cb82640e93408a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L116166)

  IDREFs

  **Result:** the new xmlRef or NULL o error.

  **Call shape [`xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L116166):**

  ```lm2
  document\xml\libxml2\xmlAddRef(input_ctxt input_doc input_value input_attr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register a new ref declaration.

  deprecated: Don't use. This function will be removed from the
  public API.

  </details>

  **C implementation:** [valid.c:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2544)

  Source: [valid.c:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2531) · [valid.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-256) · [LMX adapter: document.lm2:116153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_588c29c6d4013795).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L116540)

  Range checking routine

  **Result:** true if character valid, false otherwise

  **Call shape [`xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L116540):**

  ```lm2
  document\xml\libxml2\xmlCharInRange(input_val input_group)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Does a binary search of the range table to determine if char
  is valid

  </details>

  **C implementation:** [chvalid.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-32)

  Source: [chvalid.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-23) · [chvalid.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fchvalid.h&lang=en#line-57) · [LMX adapter: document.lm2:116531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116531)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_92b086f98320c12e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118072)

  Build a copy of an attribute table.

  **Result:** the new xmlAttributeTable or NULL in case of error.

  **Call shape [`xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118072):**

  ```lm2
  document\xml\libxml2\xmlCopyAttributeTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1826)

  Source: [valid.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1817) · [valid.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-219) · [LMX adapter: document.lm2:118065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118065)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c2a318ce38917ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111936)

  Build a copy of an element content description.

  **Result:** the new xmlElementContent or NULL in case of error.

  **Call shape [`xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111936):**

  ```lm2
  document\xml\libxml2\xmlCopyDocElementContent(input_doc input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-778)

  Source: [valid.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-768) · [valid.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-151) · [LMX adapter: document.lm2:111927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111927)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9eba0a1fa54191ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L118371)

  Copy a DTD.

  **Result:** the copied DTD or NULL if a memory allocation failed.

  **Call shape [`xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L118371):**

  ```lm2
  document\xml\libxml2\xmlCopyDtd(input_dtd)
  ```

  **C implementation:** [tree.c:4211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4211)

  Source: [tree.c:4204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4204) · [tree.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1026) · [LMX adapter: document.lm2:118364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d068c026176ebce6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L118383)

  Build a copy of an element content description. Deprecated, use #xmlCopyDocElementContent instead

  **Result:** the new xmlElementContent or NULL in case of error.

  **Call shape [`xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L118383):**

  ```lm2
  document\xml\libxml2\xmlCopyElementContent(input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-872)

  Source: [valid.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-862) · [valid.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-140) · [LMX adapter: document.lm2:118376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118376)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cde7102bcda324f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L118416)

  Build a copy of an element table.

  **Result:** the new xmlElementTable or NULL in case of error.

  **Call shape [`xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L118416):**

  ```lm2
  document\xml\libxml2\xmlCopyElementTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1339)

  Source: [valid.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1330) · [valid.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-180) · [LMX adapter: document.lm2:118409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118409)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e240510e4390922).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118460)

  Copy an enumeration attribute node (recursive).

  **Result:** the xmlEnumeration just created or NULL in case
  of error.

  **Call shape [`xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118460):**

  ```lm2
  document\xml\libxml2\xmlCopyEnumeration(input_cur)
  ```

  <a id="worked-capi_924af4708d558290"></a>
  **LMX example · `xmlCopyEnumeration`**

  Save the address returned by `xmlCopyEnumeration` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\XML_DEPRECATED_xmlEnumeration: address := document\xml\libxml2\xmlCopyEnumeration(cur)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1459)

  Source: [valid.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1449) · [valid.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-204) · [LMX adapter: document.lm2:118453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118453)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_924af4708d558290).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L118850)

  Build a copy of a notation table.

  **Result:** the new xmlNotationTable or NULL in case of error.

  **Call shape [`xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L118850):**

  ```lm2
  document\xml\libxml2\xmlCopyNotationTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2066)

  Source: [valid.c:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2057) · [valid.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-118) · [LMX adapter: document.lm2:118843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0887b42f4925913).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L117544)

  Enumeration

  **Result:** the xmlEnumeration just created or NULL in case
  of error.

  **Call shape [`xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L117544):**

  ```lm2
  document\xml\libxml2\xmlCreateEnumeration(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create and initialize an enumeration attribute node.

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1413)

  Source: [valid.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1403) · [valid.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-195) · [LMX adapter: document.lm2:117537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117537)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d3008629552ed819).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L119315)

  **Result:** the encoding from the encoding declaration. This can differ
  from the actual encoding.

  **Call shape [`xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L119315):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDeclaredEncoding(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.14.0

  </details>

  **C implementation:** [parserInternals.c:1727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1727)

  Source: [parserInternals.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1719) · [parser.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1941) · [LMX adapter: document.lm2:119309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119309)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ff146de47d138eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L114238)

  Parse a DTD.

  **Result:** the resulting xmlDtd or NULL in case of error.
  `input` will be freed by the function in any case.

  **Call shape [`xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L114238):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDtd(input_ctxt input_input input_publicId input_systemId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Option XML_PARSE_DTDLOAD should be enabled in the parser context
  to make external entities work.

  since: 2.14.0

  </details>

  **C implementation:** [parser.c:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11512)

  Source: [parser.c:11496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11496) · [parser.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1525) · [LMX adapter: document.lm2:114226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114226)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acd8b5e33404b46e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L109260)

  Dumps debug information for the DTD

  **Call shape [`xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L109260):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDTD(input_output input_dtd)
  ```

  **C implementation:** [debugXML.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1481)

  Source: [debugXML.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1474) · [debugXML.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-61) · [LMX adapter: document.lm2:109253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109253)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d1e63310542f0dc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L110962)

  This will dump the content of the attribute declaration as an XML DTD definition.

  **Call shape [`xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L110962):**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeDecl(input_buf input_attr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlSaveTree.

  </details>

  **C implementation:** [valid.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1842)

  Source: [valid.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1832) · [valid.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-230) · [LMX adapter: document.lm2:110954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110954)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_50d6a9ead9dc45bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L110975)

  This will dump the content of the attribute table as an XML DTD definition.

  **Call shape [`xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L110975):**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeTable(input_buf input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [valid.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1878)

  Source: [valid.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1868) · [valid.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-226) · [LMX adapter: document.lm2:110967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e45abf2558a1de0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L111036)

  This will dump the content of the element declaration as an XML DTD definition.

  **Call shape [`xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L111036):**

  ```lm2
  document\xml\libxml2\xmlDumpElementDecl(input_buf input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlSaveTree.

  </details>

  **C implementation:** [valid.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1354)

  Source: [valid.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1344) · [valid.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-191) · [LMX adapter: document.lm2:111028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_990b6527305c671c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L111049)

  This will dump the content of the element table as an XML DTD definition.

  **Call shape [`xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L111049):**

  ```lm2
  document\xml\libxml2\xmlDumpElementTable(input_buf input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [valid.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1390)

  Source: [valid.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1380) · [valid.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-187) · [LMX adapter: document.lm2:111041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111041)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ebd4de52e8170e32).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L111088)

  This will dump the content the notation declaration as an XML DTD definition.

  **Call shape [`xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L111088):**

  ```lm2
  document\xml\libxml2\xmlDumpNotationDecl(input_buf input_nota)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use.

  </details>

  **C implementation:** [valid.c:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2081)

  Source: [valid.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2071) · [valid.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-125) · [LMX adapter: document.lm2:111080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111080)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ebfddefe57af592).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L111100)

  XML_DEPRECATED, still used in lxml

  **Call shape [`xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L111100):**

  ```lm2
  document\xml\libxml2\xmlDumpNotationTable(input_buf input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will dump the content of the notation table as an XML
  DTD definition.

  deprecated: Don't use.

  </details>

  **C implementation:** [valid.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2103)

  Source: [valid.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2093) · [valid.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-127) · [LMX adapter: document.lm2:111093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111093)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e78000ce0eeafc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118061)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118061):**

  ```lm2
  document\xml\libxml2\xmlFreeAttributeTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1762)

  Source: [valid.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1754) · [valid.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-222) · [LMX adapter: document.lm2:118055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118055)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1a5c77d1a71e6e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111948)

  Free an element content structure. The whole subtree is removed.

  **Call shape [`xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111948):**

  ```lm2
  document\xml\libxml2\xmlFreeDocElementContent(input_doc input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-885)

  Source: [valid.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-876) · [valid.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-155) · [LMX adapter: document.lm2:111940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111940)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac9c33ea162244f0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L118360)

  Free a DTD structure.

  **Call shape [`xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L118360):**

  ```lm2
  document\xml\libxml2\xmlFreeDtd(input_cur)
  ```

  **C implementation:** [tree.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-820)

  Source: [tree.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-814) · [tree.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-984) · [LMX adapter: document.lm2:118355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118355)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96ce7b7d99cc694e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L118394)

  Free an element content structure. The whole subtree is removed. Deprecated, use #xmlFreeDocElementContent instead

  **Call shape [`xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L118394):**

  ```lm2
  document\xml\libxml2\xmlFreeElementContent(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-940)

  Source: [valid.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-931) · [valid.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-143) · [LMX adapter: document.lm2:118387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118387)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e2bacfb694b6a90).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L118405)

  Deallocate the memory used by an element hash table.

  **Call shape [`xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L118405):**

  ```lm2
  document\xml\libxml2\xmlFreeElementTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1284)

  Source: [valid.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1276) · [valid.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-183) · [LMX adapter: document.lm2:118399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118399)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_97c72168d0a38b28).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118469)

  XML_DEPRECATED, needed for custom attributeDecl SAX handler

  **Call shape [`xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118469):**

  ```lm2
  document\xml\libxml2\xmlFreeEnumeration(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free an enumeration attribute node (recursive).

  </details>

  **C implementation:** [valid.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1438)

  Source: [valid.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1432) · [valid.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-199) · [LMX adapter: document.lm2:118464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118464)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5eb0309bddfafa22).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L118501)

  Deallocate the memory used by an ID hash table.

  **Call shape [`xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L118501):**

  ```lm2
  document\xml\libxml2\xmlFreeIDTable(input_table)
  ```

  **C implementation:** [valid.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2309)

  Source: [valid.c:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2303) · [valid.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-244) · [LMX adapter: document.lm2:118496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_56ee4800bb3558f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L118839)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L118839):**

  ```lm2
  document\xml\libxml2\xmlFreeNotationTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2015)

  Source: [valid.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2007) · [valid.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-121) · [LMX adapter: document.lm2:118833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddf47dfb471428ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L119575)

  Deallocate the memory used by an Ref hash table.

  **Call shape [`xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L119575):**

  ```lm2
  document\xml\libxml2\xmlFreeRefTable(input_table)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use. This function will be removed from the
  public API.

  </details>

  **C implementation:** [valid.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2640)

  Source: [valid.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2631) · [valid.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-265) · [LMX adapter: document.lm2:119569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119569)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d4927e91f671660).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112377)

  Search the DTD for the description of this attribute on this element.

  **Result:** the xmlAttribute or NULL if not found.

  **Call shape [`xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112377):**

  ```lm2
  document\xml\libxml2\xmlGetDtdAttrDesc(input_dtd input_elem input_name)
  ```

  **C implementation:** [valid.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2919)

  Source: [valid.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2908) · [valid.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-377) · [LMX adapter: document.lm2:112367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f2d32d81c1de8016).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112349)

  Search the DTD for the description of this element.

  **Result:** the xmlElement or NULL if not found.

  **Call shape [`xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112349):**

  ```lm2
  document\xml\libxml2\xmlGetDtdElementDesc(input_dtd input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: A NULL return value can also mean that a memory allocation failed.

  </details>

  **C implementation:** [valid.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2794)

  Source: [valid.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2783) · [valid.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-393) · [LMX adapter: document.lm2:112340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112340)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_80d20bda7190e2e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111653)

  Look up a general entity in the external subset of `doc`.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111653):**

  ```lm2
  document\xml\libxml2\xmlGetDtdEntity(input_doc input_name)
  ```

  **C implementation:** [entities.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-455)

  Source: [entities.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-447) · [entities.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fentities.h&lang=en#line-132) · [LMX adapter: document.lm2:111644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111644)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59b7335254944443).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L112362)

  Search the DTD for the description of this notation.

  **Result:** the xmlNotation or NULL if not found.

  **Call shape [`xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L112362):**

  ```lm2
  document\xml\libxml2\xmlGetDtdNotationDesc(input_dtd input_name)
  ```

  **C implementation:** [valid.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2974)

  Source: [valid.c:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2965) · [valid.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-386) · [LMX adapter: document.lm2:112353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112353)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_40aabe17a237c206).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112407)

  Search the DTD for the description of this qualified attribute on this element.

  **Result:** the xmlAttribute or NULL if not found.

  **Call shape [`xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112407):**

  ```lm2
  document\xml\libxml2\xmlGetDtdQAttrDesc(input_dtd input_elem input_name input_prefix)
  ```

  **C implementation:** [valid.c:2954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2954)

  Source: [valid.c:2942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2942) · [valid.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-381) · [LMX adapter: document.lm2:112396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112396)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b7bdb58f951474c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112391)

  Search the DTD for the description of this element.

  **Result:** the xmlElement or NULL if not found.

  **Call shape [`xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112391):**

  ```lm2
  document\xml\libxml2\xmlGetDtdQElementDesc(input_dtd input_name input_prefix)
  ```

  **C implementation:** [valid.c:2897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2897)

  Source: [valid.c:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2887) · [valid.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-389) · [LMX adapter: document.lm2:112381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e198299448f99fc8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L111600)

  Search the document's ID table for the attribute with the given ID.

  **Result:** the attribute or NULL if not found.

  **Call shape [`xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L111600):**

  ```lm2
  document\xml\libxml2\xmlGetID(input_doc input_ID)
  ```

  **C implementation:** [valid.c:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2419)

  Source: [valid.c:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2410) · [valid.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-246) · [LMX adapter: document.lm2:111591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d77fc92b47fa72d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L111587)

  Find the set of references for the supplied ID.

  **Result:** the list of nodes matching the ID or NULL on error.

  **Call shape [`xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L111587):**

  ```lm2
  document\xml\libxml2\xmlGetRefs(input_doc input_ID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use. This function will be removed from the
  public API.

  </details>

  **C implementation:** [valid.c:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2759)

  Source: [valid.c:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2748) · [valid.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-277) · [LMX adapter: document.lm2:111578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111578)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d24ae257883b0736).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114882)

  Load and parse a DTD

  **Result:** the resulting xmlDtd or NULL in case of error.
  `input` will be freed by the function in any case.

  **Call shape [`xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114882):**

  ```lm2
  document\xml\libxml2\xmlIOParseDTD(input_sax input_input input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlCtxtParseDtd.

  </details>

  **C implementation:** [parser.c:11586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11586)

  Source: [parser.c:11573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11573) · [parser.h:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1545) · [LMX adapter: document.lm2:114871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114871)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3a9fa810b59d59e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111815)

  Allocate an element content structure for the document.

  **Result:** the new element content structure or NULL on
  error.

  **Call shape [`xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111815):**

  ```lm2
  document\xml\libxml2\xmlNewDocElementContent(input_doc input_name input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-707)

  Source: [valid.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-695) · [valid.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-146) · [LMX adapter: document.lm2:111804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_17455cf6f6336e6c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L111799)

  Create a DTD node.

  **Result:** a pointer to the new DTD object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L111799):**

  ```lm2
  document\xml\libxml2\xmlNewDtd(input_doc input_name input_publicId input_systemId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a document is provided, it is an error if it already has an
  external subset. If the document has no external subset, it
  will be set to the created DTD.

  To create an internal subset, use #xmlCreateIntSubset.

  </details>

  **C implementation:** [tree.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-639)

  Source: [tree.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-622) · [tree.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-977) · [LMX adapter: document.lm2:111777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111777)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e8feff7aff7bcd4a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L110209)

  Element Content

  **Result:** the new element content structure or NULL on
  error.

  **Call shape [`xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L110209):**

  ```lm2
  document\xml\libxml2\xmlNewElementContent(input_name input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocate an element content structure.
  Deprecated in favor of #xmlNewDocElementContent

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-764)

  Source: [valid.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-752) · [valid.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-133) · [LMX adapter: document.lm2:110200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110200)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62b8cf8f1d21a52c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L117644)

  Load and parse an external subset.

  **Result:** the resulting xmlDtd or NULL in case of error.

  **Call shape [`xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L117644):**

  ```lm2
  document\xml\libxml2\xmlParseDTD(input_publicId input_systemId)
  ```

  **C implementation:** [parser.c:11693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11693)

  Source: [parser.c:11684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11684) · [parser.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1542) · [LMX adapter: document.lm2:117636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117636)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05b0ba6d58181955).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L119069)

  Parse a notation declaration. Always consumes '<!'.

  **Call shape [`xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L119069):**

  ```lm2
  document\xml\libxml2\xmlParseNotationDecl(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  [82] NotationDecl ::= '<!NOTATION' S Name S (ExternalID |  PublicID)
  S? '>'

  Hence there is actually 3 choices:

  'PUBLIC' S PubidLiteral
  'PUBLIC' S PubidLiteral S SystemLiteral
  'SYSTEM' S SystemLiteral

  See the NOTE on #xmlParseExternalID.

  </details>

  **C implementation:** [parser.c:5359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5359)

  Source: [parser.c:5339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5339) · [parserInternals.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-374) · [LMX adapter: document.lm2:118997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118997)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52088940d4b447db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L119305)

  Parse an Notation attribute type.

  **Result:** the notation attribute tree built while parsing

  **Call shape [`xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L119305):**

  ```lm2
  document\xml\libxml2\xmlParseNotationType(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  Note: the leading 'NOTATION' S part has already being parsed...

  [58] NotationType ::= 'NOTATION' S '(' S? Name (S? '|' S? Name)* S? ')'

  [ VC: Notation Attributes ]
  Values of this type must match one of the notation names included
  in the declaration; all notation names in the declaration must be declared.

  </details>

  **C implementation:** [parser.c:5748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5748)

  Source: [parser.c:5730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5730) · [parserInternals.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FparserInternals.h&lang=en#line-384) · [LMX adapter: document.lm2:119291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8a800dfb6dc40326).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b0c2f4267011b5a)

  **Call form `xmlParserValidityError`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-889)

  Source: [xmlerror.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1028) · [LMX description: scientific_formats_libxml2.lmx:1000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1000)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b0c2f4267011b5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44bfd6f6e786babb)

  **Call form `xmlParserValidityWarning`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-913)

  Source: [xmlerror.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1032) · [LMX description: scientific_formats_libxml2.lmx:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44bfd6f6e786babb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L111922)

  Remove the given attribute from the document's ID table.

  **Result:** -1 if the lookup failed and 0 otherwise.

  **Call shape [`xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L111922):**

  ```lm2
  document\xml\libxml2\xmlRemoveID(input_doc input_attr)
  ```

  **C implementation:** [valid.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2394)

  Source: [valid.c:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2386) · [valid.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-253) · [LMX adapter: document.lm2:111913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111913)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a222dd0bc0519ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L111909)

  Remove the given attribute from the Ref table maintained internally.

  **Result:** -1 if the lookup failed and 0 otherwise.

  **Call shape [`xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L111909):**

  ```lm2
  document\xml\libxml2\xmlRemoveRef(input_doc input_attr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Don't use. This function will be removed from the
  public API.

  </details>

  **C implementation:** [valid.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2702)

  Source: [valid.c:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2691) · [valid.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-273) · [LMX adapter: document.lm2:111900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef22999403e11e0b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L109646)

  What to do when a notation declaration has been parsed.

  **Call shape [`xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L109646):**

  ```lm2
  document\xml\libxml2\xmlSAX2NotationDecl(input_ctx input_name input_publicId input_systemId)
  ```

  **C implementation:** [SAX2.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-718)

  Source: [SAX2.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-709) · [SAX2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FSAX2.h&lang=en#line-86) · [LMX adapter: document.lm2:109619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109619)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69c77bfd4146912b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114866)

  Load and parse an external subset.

  **Result:** the resulting xmlDtd or NULL in case of error.

  **Call shape [`xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114866):**

  ```lm2
  document\xml\libxml2\xmlSAXParseDTD(input_sax input_publicId input_systemId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlCtxtParseDtd.

  </details>

  **C implementation:** [parser.c:11634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11634)

  Source: [parser.c:11622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11622) · [parser.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1538) · [LMX adapter: document.lm2:114856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114856)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91fce35a17373938).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109833)

  This will dump the content of the element content definition Intended just for the debug routine

  **Call shape [`xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109833):**

  ```lm2
  document\xml\libxml2\xmlSnprintfElementContent(input_buf input_size input_content input_englob)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-973)

  Source: [valid.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-961) · [valid.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-159) · [LMX adapter: document.lm2:109821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109821)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ea2527d2141e380).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109850)

  **Call shape [`xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109850):**

  ```lm2
  document\xml\libxml2\xmlSprintfElementContent(input_buf input_content input_englob)
  ```

  **C implementation:** [valid.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-955)

  Source: [valid.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-166) · [LMX adapter: document.lm2:109838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109838) · [valid.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9a58efbd621692e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L119761)

  Retrieve the validity status from the parser context

  **Result:** the flag value 1 if valid, 0 if no, and -1 in case of error

  **Call shape [`xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L119761):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsValid(input_reader)
  ```

  **C implementation:** [xmlreader.c:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4679)

  Source: [xmlreader.c:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4672) · [xmlreader.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-298) · [LMX adapter: document.lm2:119683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119683)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8f7bfd51e23ef8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108185)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108185):**

  ```lm2
  document\xml\libxml2\xmlThrDefDoValidityCheckingDefaultValue(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlParserOption XML_PARSE_DTDVALID.

  </details>

  **C implementation:** [globals.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-900)

  Source: [globals.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-892) · [parser.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1441) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_962e810c6d3a30d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108218)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108218):**

  ```lm2
  document\xml\libxml2\xmlThrDefLoadExtDtdDefaultValue(input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use xmlParserOption XML_PARSE_DTDLOAD.

  </details>

  **C implementation:** [globals.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1018)

  Source: [globals.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1010) · [parser.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fparser.h&lang=en#line-1447) · [LMX adapter: document.lm2:108178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e28977792512ab6d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L116447)

  Validation based on the regexp support

  **Result:** 1 in case of success, 0 in case of error

  **Call shape [`xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L116447):**

  ```lm2
  document\xml\libxml2\xmlValidBuildContentModel(input_ctxt input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  (Re)Build the automata associated to the content model of this
  element

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [valid.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-597)

  Source: [valid.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-586) · [valid.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-420) · [LMX adapter: document.lm2:116438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116438)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea5ae671f30e91b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L112425)

  Build/extend a list of potential children allowed by the content tree

  **Result:** the number of element in the list, or -1 in case of error.

  **Call shape [`xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L112425):**

  ```lm2
  document\xml\libxml2\xmlValidGetPotentialChildren(input_ctree input_names input_len input_max)
  ```

  **C implementation:** [valid.c:6406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6406)

  Source: [valid.c:6395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6395) · [valid.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-399) · [LMX adapter: document.lm2:112412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1d19851a0f102a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L113295)

  only needed for `xmllint --insert`

  **Result:** the number of element in the list, or -1 in case of error. If
  the function returns the value `max` the caller is invited to grow the
  receiving array and retry.

  **Call shape [`xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L113295):**

  ```lm2
  document\xml\libxml2\xmlValidGetValidElements(input_prev input_next input_names input_max)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns the list of authorized children to insert
  within an existing tree while respecting the validity constraints
  forced by the Dtd. The insertion point is defined using `prev` and
  `next` in the following ways:
  to insert before 'node': xmlValidGetValidElements(node->prev, node, ...
  to insert next 'node': xmlValidGetValidElements(node, node->next, ...
  to replace 'node': xmlValidGetValidElements(node->prev, node->next, ...
  to prepend a child to 'node': xmlValidGetValidElements(NULL, node->childs,
  to append a child to 'node': xmlValidGetValidElements(node->last, NULL, ...

  pointers to the element names are inserted at the beginning of the array
  and do not need to be freed.

  deprecated: This feature will be removed.

  </details>

  **C implementation:** [valid.c:6472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6472)

  Source: [valid.c:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6446) · [valid.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-404) · [LMX adapter: document.lm2:113282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113282)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96b95b90fd4e63b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L112144)

  Performs the validation-related extra step of the normalization of attribute values:

  **Result:** a new normalized string if normalization is needed, NULL
  otherwise. The caller must free the returned value.

  **Call shape [`xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L112144):**

  ```lm2
  document\xml\libxml2\xmlValidNormalizeAttributeValue(input_doc input_elem input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  If the declared value is not CDATA, then the XML processor must further
  process the normalized attribute value by discarding any leading and
  trailing space (\#x20) characters, and by replacing sequences of space
  (\#x20) characters by single space (\#x20) character.

  </details>

  **C implementation:** [valid.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3576)

  Source: [valid.c:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3556) · [valid.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fvalid.h&lang=en#line-301) · [LMX adapter: document.lm2:112131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a081a2d4e63784d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
