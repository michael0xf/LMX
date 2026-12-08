# DTD and document validation

DTD and document validation — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107393) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-validation"></a>
## DTD and document validation

A DTD declares elements, attributes and entities. Validation compares a document with those declarations; DTD writer functions produce declaration text rather than validate a document.

### Writing DTD declarations

| Arguments | Meaning and use |
| --- | --- |
| `writer` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `pubid`, `sysid`, `content` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer and declaration format; pe selects a parameter entity, ndataid identifies an external unparsed entity’s notation, and subset supplies DTD text. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L120315)

  End an xml DTD.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L120315):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTD(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2855)

  Source: [xmlwriter.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2848) · [xmlwriter.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6bfb57516dce31b2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L120322)

  End an xml DTD attribute list.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L120322):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDAttlist(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3344)

  Source: [xmlwriter.c:3337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3337) · [xmlwriter.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a61c66b5c43f7542).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L120329)

  End an xml DTD element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L120329):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDElement(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3117)

  Source: [xmlwriter.c:3110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3110) · [xmlwriter.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_026b7e57b1db7507).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L120336)

  End an xml DTD entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L120336):**

  ```lm2
  document\xml\libxml2\xmlTextWriterEndDTDEntity(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3585)

  Source: [xmlwriter.c:3578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3578) · [xmlwriter.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5df57ce24fac0a23).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L116164)

  DTD

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L116164):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTD(input_writer input_name input_pubid input_sysid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2720)

  Source: [xmlwriter.c:2710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2710) · [xmlwriter.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9c8bd681fe778d17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115860)

  DTD attribute list definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115860):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDAttlist(input_writer input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3259)

  Source: [xmlwriter.c:3251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3251) · [xmlwriter.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_158b5d4c447ff4a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115868)

  DTD element definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115868):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDElement(input_writer input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3032)

  Source: [xmlwriter.c:3024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3024) · [xmlwriter.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d9cd1b14cc5b1c4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115717)

  DTD entity definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115717):**

  ```lm2
  document\xml\libxml2\xmlTextWriterStartDTDEntity(input_writer input_pe input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3487)

  Source: [xmlwriter.c:3478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3478) · [xmlwriter.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_da31f2a133cb9acf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L116116)

  Write a DTD.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L116116):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTD(input_writer input_name input_pubid input_sysid input_subset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2997)

  Source: [xmlwriter.c:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2986) · [xmlwriter.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_718acdb1b7d1f13c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L116008)

  Write a DTD ATTLIST.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L116008):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDAttlist(input_writer input_name input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3450)

  Source: [xmlwriter.c:3441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3441) · [xmlwriter.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fe6d907f2dcf766).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L116017)

  Write a DTD element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L116017):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDElement(input_writer input_name input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3223)

  Source: [xmlwriter.c:3214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3214) · [xmlwriter.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3a048fa0eb5007e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115779)

  Write a DTD entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115779):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDEntity(input_writer input_pe input_name input_pubid input_sysid input_ndataid input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3707)

  Source: [xmlwriter.c:3694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3694) · [xmlwriter.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df084bc4133e66ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115801)

  Write a DTD external entity. The entity must have been started with #xmlTextWriterStartDTDEntity

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115801):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntity(input_writer input_pe input_name input_pubid input_sysid input_ndataid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3780)

  Source: [xmlwriter.c:3768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3768) · [xmlwriter.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f3a93dcb4c4b2463).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L116218)

  Write the contents of a DTD external entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L116218):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDExternalEntityContents(input_writer input_pubid input_sysid input_ndataid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3826)

  Source: [xmlwriter.c:3816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3816) · [xmlwriter.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16b402ee722004bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115755)

  Write a DTD internal entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115755):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDInternalEntity(input_writer input_pe input_name input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3738)

  Source: [xmlwriter.c:3728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3728) · [xmlwriter.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5b80508aa1d4120a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L116174)

  DTD notation definition

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L116174):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteDTDNotation(input_writer input_name input_pubid input_sysid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3956)

  Source: [xmlwriter.c:3946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3946) · [xmlwriter.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5ed4629630027322).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a55fb169581992f)

  DTD conveniency functions

  **Call form `xmlTextWriterWriteFormatDTD`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2935)

  Source: [xmlwriter.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L310) · [xmlwriter.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a55fb169581992f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_003209f3e09701ac)

  DTD attribute list definition conveniency functions

  **Call form `xmlTextWriterWriteFormatDTDAttlist`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3396)

  Source: [xmlwriter.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L378) · [xmlwriter.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_003209f3e09701ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_995ce271d0a52e1e)

  DTD element definition conveniency functions

  **Call form `xmlTextWriterWriteFormatDTDElement`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3169)

  Source: [xmlwriter.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L348) · [xmlwriter.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_995ce271d0a52e1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd4c6b18ab159777)

  DTD entity definition conveniency functions

  **Call form `xmlTextWriterWriteFormatDTDInternalEntity`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlwriter.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3644)

  Source: [xmlwriter.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L408) · [xmlwriter.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd4c6b18ab159777).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L116063)

  Write a DTD with a formatted markup declarations part.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L116063):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTD(input_writer input_name input_pubid input_sysid input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-2964)

  Source: [xmlwriter.c:2952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L2952) · [xmlwriter.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dcc8d03ee95773e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115930)

  Write a formatted DTD ATTLIST.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115930):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDAttlist(input_writer input_name input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3421)

  Source: [xmlwriter.c:3411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3411) · [xmlwriter.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4fe618a16f0a6b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115940)

  Write a formatted DTD element.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115940):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDElement(input_writer input_name input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3194)

  Source: [xmlwriter.c:3184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3184) · [xmlwriter.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c92e99246467268a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115737)

  Write a formatted DTD internal entity.

  **Result:** the bytes written (may be 0 because of buffering) or -1 in case of error

  **Call shape [`xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L115737):**

  ```lm2
  document\xml\libxml2\xmlTextWriterWriteVFormatDTDInternalEntity(input_writer input_pe input_name input_format input_argptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlwriter.c:3672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlwriter.c&lang=en#line-3672)

  Source: [xmlwriter.c:3661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlwriter.c#L3661) · [xmlwriter.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06b48d75e9902be9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Validating documents and values

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | A document, node or text value/length to validate and its DTD/Relax NG/XSD model. QName/namespace identifies the element under validation. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L119586)

  **Result:** the validation context.

  **Call shape [`xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L119586):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetValidCtxt(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:3295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-3295)

  Source: [parserInternals.c:3288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L3288) · [parser.h:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1936)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2ec2ebaa42c89d1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L114236)

  Validate a document.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L114236):**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDocument(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6380)

  Source: [valid.c:6365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6365) · [parser.h:1530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b217c1560f490885).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L114252)

  Validate a document against a DTD.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L114252):**

  ```lm2
  document\xml\libxml2\xmlCtxtValidateDtd(input_ctxt input_doc input_dtd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6118)

  Source: [valid.c:6105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6105) · [parser.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9504dafc05a868de).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L120425)

  Free a validation context structure.

  **Call shape [`xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L120425):**

  ```lm2
  document\xml\libxml2\xmlFreeValidCtxt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-683)

  Source: [valid.c:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L677) · [valid.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9663ba690f3ce2e9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L120499)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L120499):**

  ```lm2
  document\xml\libxml2\xmlIsBaseChar(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-87)

  Source: [chvalid.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L80) · [chvalid.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a660bfa071fdc92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L120505)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L120505):**

  ```lm2
  document\xml\libxml2\xmlIsBlank(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-99)

  Source: [chvalid.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L92) · [chvalid.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_66ca1f3c23b7103c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L120511)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L120511):**

  ```lm2
  document\xml\libxml2\xmlIsChar(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-111)

  Source: [chvalid.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L104) · [chvalid.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_546903b7b98feb45).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L120517)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L120517):**

  ```lm2
  document\xml\libxml2\xmlIsCombining(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-123)

  Source: [chvalid.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L116) · [chvalid.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b78bfcc1fa497252).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L120523)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L120523):**

  ```lm2
  document\xml\libxml2\xmlIsDigit(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-135)

  Source: [chvalid.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L128) · [chvalid.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf9aa9c3346a9041).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L120529)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L120529):**

  ```lm2
  document\xml\libxml2\xmlIsExtender(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-147)

  Source: [chvalid.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L140) · [chvalid.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae6146a8c138b3f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L112253)

  Determine whether an attribute is of type ID. In case we have DTD(s) then this is done if DTD loading has been requested. In case of HTML documents parsed with the HTML parser, ID detection is done systematically.

  **Result:** 0 or 1 depending on the lookup result or -1 if a memory
  allocation failed.

  **Call shape [`xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L112253):**

  ```lm2
  document\xml\libxml2\xmlIsID(input_doc input_elem input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2326)

  Source: [valid.c:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2313) · [valid.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_63fafcd16ed9c0b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L120535)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L120535):**

  ```lm2
  document\xml\libxml2\xmlIsIdeographic(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-159)

  Source: [chvalid.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L152) · [chvalid.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_644171fc08bb8b74).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L111709)

  Search in the DTDs whether an element accepts mixed content or ANY (basically if it is supposed to accept text children).

  **Result:** 0 if no, 1 if yes, and -1 if no element description
  is available.

  **Call shape [`xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L111709):**

  ```lm2
  document\xml\libxml2\xmlIsMixedElement(input_doc input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3031)

  Source: [valid.c:3018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3018) · [valid.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d52c3619d8d23a13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L120541)

  **Result:** true if argument valid, false otherwise

  **Call shape [`xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L120541):**

  ```lm2
  document\xml\libxml2\xmlIsPubidChar(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-171)

  Source: [chvalid.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L164) · [chvalid.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_977e5959e439679b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L112237)

  Determine whether an attribute is of type Ref. In case we have DTD(s) then this is simple, otherwise we use an heuristic: name Ref (upper or lowercase).

  **Result:** 0 or 1 depending on the lookup result.

  **Call shape [`xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L112237):**

  ```lm2
  document\xml\libxml2\xmlIsRef(input_doc input_elem input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2658)

  Source: [valid.c:2644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2644) · [valid.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a4c3d2b329b3b8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L117230)

  Allocate/Release Validation Contexts

  **Result:** the new validation context or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L117230):**

  ```lm2
  document\xml\libxml2\xmlNewValidCtxt()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [valid.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-664)

  Source: [valid.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L658) · [valid.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_74805546136987d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L115141)

  Use RelaxNG schema to validate the document as it is processed. Activation is only possible before the first Read(). If `rng` is NULL, then RelaxNG schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L115141):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidate(input_reader input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlreader.c:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4364)

  Source: [xmlreader.c:4353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4353) · [xmlreader.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a8b8c49d21d9449f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115470)

  Use RelaxNG schema context to validate the document as it is processed. Activation is only possible before the first Read(). If `ctxt` is NULL, then RelaxNG schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115470):**

  ```lm2
  document\xml\libxml2\xmlTextReaderRelaxNGValidateCtxt(input_reader input_ctxt input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlreader.c:4346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4346)

  Source: [xmlreader.c:4334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4334) · [xmlreader.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_297e212b4f9b914c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: RELAX NG](https://en.wikipedia.org/wiki/RELAX_NG) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L115155)

  Use W3C XSD schema to validate the document as it is processed. Activation is only possible before the first Read(). If `xsd` is NULL, then XML Schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L115155):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidate(input_reader input_xsd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlreader.c:4327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4327)

  Source: [xmlreader.c:4316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4316) · [xmlreader.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c1147984bfecf67c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115503)

  Use W3C XSD schema context to validate the document as it is processed. Activation is only possible before the first Read(). If `ctxt` is NULL, then XML Schema validation is deactivated.

  **Result:** 0 in case the schemas validation could be (de)activated and
  -1 in case of error.

  **Call shape [`xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L115503):**

  ```lm2
  document\xml\libxml2\xmlTextReaderSchemaValidateCtxt(input_reader input_ctxt input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlreader.c:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4309)

  Source: [xmlreader.c:4297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4297) · [xmlreader.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddbfcca0964dfb19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML Schema (W3C)](https://en.wikipedia.org/wiki/XML_Schema_%28W3C%29) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116508)

  Performs the validation-related extra step of the normalization of attribute values:

  **Result:** a new normalized string if normalization is needed, NULL
  otherwise. The caller must free the returned value.

  **Call shape [`xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116508):**

  ```lm2
  document\xml\libxml2\xmlValidCtxtNormalizeAttributeValue(input_ctxt input_doc input_elem input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3483)

  Source: [valid.c:3459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3459) · [valid.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd8c1c7c57d3606e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116373)

  Try to validate a single attribute definition. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116373):**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeDecl(input_ctxt input_doc input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3640)

  Source: [valid.c:3620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3620) · [valid.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ff46f37155dadb7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116732)

  Validate that the given attribute value matches the proper production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L116732):**

  ```lm2
  document\xml\libxml2\xmlValidateAttributeValue(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3334)

  Source: [valid.c:3309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3309) · [valid.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_797deeff265b4d61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L116305)

  Try to validate the document instance.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L116305):**

  ```lm2
  document\xml\libxml2\xmlValidateDocument(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6361)

  Source: [valid.c:6346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6346) · [valid.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d381f041796c030c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L116276)

  Performs the final step of document validation once all the incremental validation steps have been completed.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L116276):**

  ```lm2
  document\xml\libxml2\xmlValidateDocumentFinal(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6004)

  Source: [valid.c:5988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5988) · [valid.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_288ec1be5dfaddb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L116389)

  Try to validate the document against the DTD instance.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L116389):**

  ```lm2
  document\xml\libxml2\xmlValidateDtd(input_ctxt input_doc input_dtd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6061)

  Source: [valid.c:6047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6047) · [valid.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb5688a264e7da97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L116284)

  Performs the final validation steps of DTD content once all the subsets have been parsed.

  **Result:** 1 if valid or 0 if invalid and -1 if not well-formed.

  **Call shape [`xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L116284):**

  ```lm2
  document\xml\libxml2\xmlValidateDtdFinal(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6223)

  Source: [valid.c:6204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6204) · [valid.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f49028a4af8ad6f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L116438)

  Try to validate the subtree under an element.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L116438):**

  ```lm2
  document\xml\libxml2\xmlValidateElement(input_ctxt input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5809)

  Source: [valid.c:5799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5799) · [valid.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cc1ecf5eaa3aed25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116406)

  Try to validate a single element definition. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116406):**

  ```lm2
  document\xml\libxml2\xmlValidateElementDecl(input_ctxt input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3768)

  Source: [valid.c:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3750) · [valid.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08a57dc09b51598d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L110006)

  Some helper functions

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L110006):**

  ```lm2
  document\xml\libxml2\xmlValidateNCName(input_value input_space)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-355)

  Source: [tree.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L346) · [tree.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L939)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6dff3e929aeedc61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L110014)

  Check that a value conforms to the lexical space of NMToken

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L110014):**

  ```lm2
  document\xml\libxml2\xmlValidateNMToken(input_value input_space)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-468)

  Source: [tree.c:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L459) · [tree.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L953)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_98484020db25d502).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L110022)

  Check that a value conforms to the lexical space of Name

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L110022):**

  ```lm2
  document\xml\libxml2\xmlValidateName(input_value input_space)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-433)

  Source: [tree.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L424) · [tree.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L950)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aefecff9b0ae97b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L118036)

  Validate that the given value matches the Name production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L118036):**

  ```lm2
  document\xml\libxml2\xmlValidateNameValue(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3112)

  Source: [valid.c:3104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3104) · [valid.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_03844ef054e50807).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L118043)

  Validate that the given value matches the Names production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L118043):**

  ```lm2
  document\xml\libxml2\xmlValidateNamesValue(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3157)

  Source: [valid.c:3149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3149) · [valid.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4343db7ce5d44817).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L118050)

  Validate that the given value matches the Nmtoken production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L118050):**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokenValue(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3190)

  Source: [valid.c:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3180) · [valid.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fddbddf739579c24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L118057)

  Validate that the given value matches the Nmtokens production.

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L118057):**

  ```lm2
  document\xml\libxml2\xmlValidateNmtokensValue(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3246)

  Source: [valid.c:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3236) · [valid.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6cf43b6327e21f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116543)

  **Call shape [`xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116543):**

  ```lm2
  document\xml\libxml2\xmlValidateNotationDecl(input_ctxt input_doc input_nota)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3265)

  Source: [valid.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5f670b24fae27ee9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L116321)

  Validate that the given name match a notation declaration. [ VC: Notation Declared ]

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L116321):**

  ```lm2
  document\xml\libxml2\xmlValidateNotationUse(input_ctxt input_doc input_notationName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2998)

  Source: [valid.c:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2985) · [valid.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4efc2377ccfd03b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L116529)

  Try to validate a single attribute for an element. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L116529):**

  ```lm2
  document\xml\libxml2\xmlValidateOneAttribute(input_ctxt input_doc input_elem input_attr input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3895)

  Source: [valid.c:3868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3868) · [valid.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_536ee64d58f86173).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L116423)

  Try to validate a single element and its attributes. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L116423):**

  ```lm2
  document\xml\libxml2\xmlValidateOneElement(input_ctxt input_doc input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5457)

  Source: [valid.c:5436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5436) · [valid.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_611084e0ec20e5ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L116487)

  Try to validate a single namespace declaration for an element. Performs the following checks as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L116487):**

  ```lm2
  document\xml\libxml2\xmlValidateOneNamespace(input_ctxt input_doc input_elem input_prefix input_ns input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-4066)

  Source: [valid.c:4038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L4038) · [valid.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_67f2dc13b0c54c47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L116454)

  **Call shape [`xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L116454):**

  ```lm2
  document\xml\libxml2\xmlValidatePopElement(input_ctxt input_doc input_elem input_qname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5390)

  Source: [valid.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ef6d032787434a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L116262)

  Check the CData parsed for validation in the current stack.

  **Result:** 1 if no validation problem was found or 0 otherwise.

  **Call shape [`xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L116262):**

  ```lm2
  document\xml\libxml2\xmlValidatePushCData(input_ctxt input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:5318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5318)

  Source: [valid.c:5307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5307) · [valid.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_845b73372ab2b7ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L116464)

  Push a new element start on the validation stack.

  **Result:** 1 if no validation problem was found or 0 otherwise.

  **Call shape [`xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L116464):**

  ```lm2
  document\xml\libxml2\xmlValidatePushElement(input_ctxt input_doc input_elem input_qname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5221)

  Source: [valid.c:5209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5209) · [valid.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9c6ebabe7da6e363).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L110030)

  Check that a value conforms to the lexical space of QName

  **Result:** 0 if this validates, a positive error code number otherwise
  and -1 in case of internal or API error.

  **Call shape [`xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L110030):**

  ```lm2
  document\xml\libxml2\xmlValidateQName(input_value input_space)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-390)

  Source: [tree.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L381) · [tree.h:947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L947)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e842b43d81287ebd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L116292)

  Try to validate the root element. Performs the following check as described by the XML-1.0 recommendation:

  **Result:** 1 if valid or 0 otherwise.

  **Call shape [`xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L116292):**

  ```lm2
  document\xml\libxml2\xmlValidateRoot(input_ctxt input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-5747)

  Source: [valid.c:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L5730) · [valid.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1414c6919e479786).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Declarations, IDs and references

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116571)

  Attribute

  **Result:** the attribute decl or NULL on error.

  **Call shape [`xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L116571):**

  ```lm2
  document\xml\libxml2\xmlAddAttributeDecl(input_ctxt input_dtd input_elem input_name input_ns input_type input_def input_defaultValue input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1568)

  Source: [valid.c:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1553) · [valid.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91fb2a9233db601a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111802)

  Add a new entity to the document's external subset.

  **Result:** a pointer to the entity or NULL in case of error

  **Call shape [`xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111802):**

  ```lm2
  document\xml\libxml2\xmlAddDtdEntity(input_doc input_name input_type input_publicId input_systemId input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-347)

  Source: [entities.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L333) · [entities.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5d421e366c4a2670).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116611)

  Element

  **Result:** the entity or NULL on error.

  **Call shape [`xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L116611):**

  ```lm2
  document\xml\libxml2\xmlAddElementDecl(input_ctxt input_dtd input_name input_type input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1103)

  Source: [valid.c:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1092) · [valid.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1972206efd2a2ca0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L116356)

  Add an attribute to the docment's ID table.

  **Result:** the new xmlID or NULL on error.

  **Call shape [`xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L116356):**

  ```lm2
  document\xml\libxml2\xmlAddID(input_ctxt input_doc input_value input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2273)

  Source: [valid.c:2263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2263) · [valid.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bc6c5b4eab203ae8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L110600)

  IDs

  **Result:** 1 on success, 0 if the ID already exists, -1 if a memory
  allocation fails.

  **Call shape [`xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L110600):**

  ```lm2
  document\xml\libxml2\xmlAddIDSafe(input_attr input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2259)

  Source: [valid.c:2248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2248) · [valid.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ec29c264d270ac1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116591)

  Notation

  **Result:** the notation or NULL on error.

  **Call shape [`xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L116591):**

  ```lm2
  document\xml\libxml2\xmlAddNotationDecl(input_ctxt input_dtd input_name input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1925)

  Source: [valid.c:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1914) · [valid.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8cb82640e93408a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L116339)

  IDREFs

  **Result:** the new xmlRef or NULL o error.

  **Call shape [`xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L116339):**

  ```lm2
  document\xml\libxml2\xmlAddRef(input_ctxt input_doc input_value input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2544)

  Source: [valid.c:2531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2531) · [valid.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_588c29c6d4013795).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L116718)

  Range checking routine

  **Result:** true if character valid, false otherwise

  **Call shape [`xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L116718):**

  ```lm2
  document\xml\libxml2\xmlCharInRange(input_val input_group)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [chvalid.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fchvalid.c&lang=en#line-32)

  Source: [chvalid.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/chvalid.c#L23) · [chvalid.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_92b086f98320c12e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118261)

  Build a copy of an attribute table.

  **Result:** the new xmlAttributeTable or NULL in case of error.

  **Call shape [`xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118261):**

  ```lm2
  document\xml\libxml2\xmlCopyAttributeTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1826)

  Source: [valid.c:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1817) · [valid.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c2a318ce38917ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L112011)

  Build a copy of an element content description.

  **Result:** the new xmlElementContent or NULL in case of error.

  **Call shape [`xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L112011):**

  ```lm2
  document\xml\libxml2\xmlCopyDocElementContent(input_doc input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-778)

  Source: [valid.c:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L768) · [valid.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9eba0a1fa54191ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L118560)

  Copy a DTD.

  **Result:** the copied DTD or NULL if a memory allocation failed.

  **Call shape [`xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L118560):**

  ```lm2
  document\xml\libxml2\xmlCopyDtd(input_dtd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:4211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4211)

  Source: [tree.c:4204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L4204) · [tree.h:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1026)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d068c026176ebce6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L118572)

  Build a copy of an element content description. Deprecated, use #xmlCopyDocElementContent instead

  **Result:** the new xmlElementContent or NULL in case of error.

  **Call shape [`xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L118572):**

  ```lm2
  document\xml\libxml2\xmlCopyElementContent(input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-872)

  Source: [valid.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L862) · [valid.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cde7102bcda324f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L118605)

  Build a copy of an element table.

  **Result:** the new xmlElementTable or NULL in case of error.

  **Call shape [`xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L118605):**

  ```lm2
  document\xml\libxml2\xmlCopyElementTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1339)

  Source: [valid.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1330) · [valid.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e240510e4390922).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118649)

  Copy an enumeration attribute node (recursive).

  **Result:** the xmlEnumeration just created or NULL in case
  of error.

  **Call shape [`xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118649):**

  ```lm2
  document\xml\libxml2\xmlCopyEnumeration(input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1459)

  Source: [valid.c:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1449) · [valid.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_924af4708d558290).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L119045)

  Build a copy of a notation table.

  **Result:** the new xmlNotationTable or NULL in case of error.

  **Call shape [`xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L119045):**

  ```lm2
  document\xml\libxml2\xmlCopyNotationTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2066)

  Source: [valid.c:2057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2057) · [valid.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0887b42f4925913).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L117721)

  Enumeration

  **Result:** the xmlEnumeration just created or NULL in case
  of error.

  **Call shape [`xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L117721):**

  ```lm2
  document\xml\libxml2\xmlCreateEnumeration(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1413)

  Source: [valid.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1403) · [valid.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d3008629552ed819).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L119510)

  **Result:** the encoding from the encoding declaration. This can differ
  from the actual encoding.

  **Call shape [`xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L119510):**

  ```lm2
  document\xml\libxml2\xmlCtxtGetDeclaredEncoding(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parserInternals.c:1727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-1727)

  Source: [parserInternals.c:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parserInternals.c#L1719) · [parser.h:1941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ff146de47d138eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L114365)

  Parse a DTD.

  **Result:** the resulting xmlDtd or NULL in case of error.
  `input` will be freed by the function in any case.

  **Call shape [`xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L114365):**

  ```lm2
  document\xml\libxml2\xmlCtxtParseDtd(input_ctxt input_input input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11512)

  Source: [parser.c:11496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11496) · [parser.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acd8b5e33404b46e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L109293)

  Dumps debug information for the DTD

  **Call shape [`xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L109293):**

  ```lm2
  document\xml\libxml2\xmlDebugDumpDTD(input_output input_dtd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [debugXML.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1481)

  Source: [debugXML.c:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/debugXML.c#L1474) · [debugXML.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d1e63310542f0dc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L111025)

  This will dump the content of the attribute declaration as an XML DTD definition.

  **Call shape [`xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L111025):**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeDecl(input_buf input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1842)

  Source: [valid.c:1832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1832) · [valid.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_50d6a9ead9dc45bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L111038)

  This will dump the content of the attribute table as an XML DTD definition.

  **Call shape [`xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L111038):**

  ```lm2
  document\xml\libxml2\xmlDumpAttributeTable(input_buf input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1878)

  Source: [valid.c:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1868) · [valid.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e45abf2558a1de0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L111100)

  This will dump the content of the element declaration as an XML DTD definition.

  **Call shape [`xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L111100):**

  ```lm2
  document\xml\libxml2\xmlDumpElementDecl(input_buf input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1354)

  Source: [valid.c:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1344) · [valid.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_990b6527305c671c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L111113)

  This will dump the content of the element table as an XML DTD definition.

  **Call shape [`xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L111113):**

  ```lm2
  document\xml\libxml2\xmlDumpElementTable(input_buf input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1390)

  Source: [valid.c:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1380) · [valid.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ebd4de52e8170e32).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L111152)

  This will dump the content the notation declaration as an XML DTD definition.

  **Call shape [`xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L111152):**

  ```lm2
  document\xml\libxml2\xmlDumpNotationDecl(input_buf input_nota)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2081)

  Source: [valid.c:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2071) · [valid.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ebfddefe57af592).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L111164)

  XML_DEPRECATED, still used in lxml

  **Call shape [`xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L111164):**

  ```lm2
  document\xml\libxml2\xmlDumpNotationTable(input_buf input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2103)

  Source: [valid.c:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2093) · [valid.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5e78000ce0eeafc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118250)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L118250):**

  ```lm2
  document\xml\libxml2\xmlFreeAttributeTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1762)

  Source: [valid.c:1754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1754) · [valid.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e1a5c77d1a71e6e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L112023)

  Free an element content structure. The whole subtree is removed.

  **Call shape [`xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L112023):**

  ```lm2
  document\xml\libxml2\xmlFreeDocElementContent(input_doc input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-885)

  Source: [valid.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L876) · [valid.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac9c33ea162244f0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L118549)

  Free a DTD structure.

  **Call shape [`xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L118549):**

  ```lm2
  document\xml\libxml2\xmlFreeDtd(input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-820)

  Source: [tree.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L814) · [tree.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96ce7b7d99cc694e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L118583)

  Free an element content structure. The whole subtree is removed. Deprecated, use #xmlFreeDocElementContent instead

  **Call shape [`xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L118583):**

  ```lm2
  document\xml\libxml2\xmlFreeElementContent(input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-940)

  Source: [valid.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L931) · [valid.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e2bacfb694b6a90).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L118594)

  Deallocate the memory used by an element hash table.

  **Call shape [`xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L118594):**

  ```lm2
  document\xml\libxml2\xmlFreeElementTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1284)

  Source: [valid.c:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1276) · [valid.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_97c72168d0a38b28).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118658)

  XML_DEPRECATED, needed for custom attributeDecl SAX handler

  **Call shape [`xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L118658):**

  ```lm2
  document\xml\libxml2\xmlFreeEnumeration(input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-1438)

  Source: [valid.c:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L1432) · [valid.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5eb0309bddfafa22).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L118690)

  Deallocate the memory used by an ID hash table.

  **Call shape [`xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L118690):**

  ```lm2
  document\xml\libxml2\xmlFreeIDTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2309)

  Source: [valid.c:2303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2303) · [valid.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_56ee4800bb3558f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L119034)

  Deallocate the memory used by an entities hash table.

  **Call shape [`xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L119034):**

  ```lm2
  document\xml\libxml2\xmlFreeNotationTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2015)

  Source: [valid.c:2007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2007) · [valid.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddf47dfb471428ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L119770)

  Deallocate the memory used by an Ref hash table.

  **Call shape [`xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L119770):**

  ```lm2
  document\xml\libxml2\xmlFreeRefTable(input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2640)

  Source: [valid.c:2631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2631) · [valid.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d4927e91f671660).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112457)

  Search the DTD for the description of this attribute on this element.

  **Result:** the xmlAttribute or NULL if not found.

  **Call shape [`xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112457):**

  ```lm2
  document\xml\libxml2\xmlGetDtdAttrDesc(input_dtd input_elem input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2919)

  Source: [valid.c:2908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2908) · [valid.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f2d32d81c1de8016).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112428)

  Search the DTD for the description of this element.

  **Result:** the xmlElement or NULL if not found.

  **Call shape [`xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112428):**

  ```lm2
  document\xml\libxml2\xmlGetDtdElementDesc(input_dtd input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2794)

  Source: [valid.c:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2783) · [valid.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_80d20bda7190e2e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111722)

  Look up a general entity in the external subset of `doc`.

  **Result:** a pointer to the entity or NULL if not found.

  **Call shape [`xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L111722):**

  ```lm2
  document\xml\libxml2\xmlGetDtdEntity(input_doc input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entities.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fentities.c&lang=en#line-455)

  Source: [entities.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/entities.c#L447) · [entities.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_59b7335254944443).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L112441)

  Search the DTD for the description of this notation.

  **Result:** the xmlNotation or NULL if not found.

  **Call shape [`xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L112441):**

  ```lm2
  document\xml\libxml2\xmlGetDtdNotationDesc(input_dtd input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2974)

  Source: [valid.c:2965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2965) · [valid.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_40aabe17a237c206).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112490)

  Search the DTD for the description of this qualified attribute on this element.

  **Result:** the xmlAttribute or NULL if not found.

  **Call shape [`xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L112490):**

  ```lm2
  document\xml\libxml2\xmlGetDtdQAttrDesc(input_dtd input_elem input_name input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2954)

  Source: [valid.c:2942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2942) · [valid.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b7bdb58f951474c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112472)

  Search the DTD for the description of this element.

  **Result:** the xmlElement or NULL if not found.

  **Call shape [`xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L112472):**

  ```lm2
  document\xml\libxml2\xmlGetDtdQElementDesc(input_dtd input_name input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2897)

  Source: [valid.c:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2887) · [valid.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e198299448f99fc8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L111669)

  Search the document's ID table for the attribute with the given ID.

  **Result:** the attribute or NULL if not found.

  **Call shape [`xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L111669):**

  ```lm2
  document\xml\libxml2\xmlGetID(input_doc input_ID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2419)

  Source: [valid.c:2410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2410) · [valid.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d77fc92b47fa72d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L111656)

  Find the set of references for the supplied ID.

  **Result:** the list of nodes matching the ID or NULL on error.

  **Call shape [`xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L111656):**

  ```lm2
  document\xml\libxml2\xmlGetRefs(input_doc input_ID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2759)

  Source: [valid.c:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2748) · [valid.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d24ae257883b0736).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L115015)

  Load and parse a DTD

  **Result:** the resulting xmlDtd or NULL in case of error.
  `input` will be freed by the function in any case.

  **Call shape [`xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L115015):**

  ```lm2
  document\xml\libxml2\xmlIOParseDTD(input_sax input_input input_enc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:11586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11586)

  Source: [parser.c:11573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11573) · [parser.h:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3a9fa810b59d59e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111890)

  Allocate an element content structure for the document.

  **Result:** the new element content structure or NULL on
  error.

  **Call shape [`xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L111890):**

  ```lm2
  document\xml\libxml2\xmlNewDocElementContent(input_doc input_name input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-707)

  Source: [valid.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L695) · [valid.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_17455cf6f6336e6c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L111874)

  Create a DTD node.

  **Result:** a pointer to the new DTD object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L111874):**

  ```lm2
  document\xml\libxml2\xmlNewDtd(input_doc input_name input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tree.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-639)

  Source: [tree.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/tree.c#L622) · [tree.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e8feff7aff7bcd4a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L110258)

  Element Content

  **Result:** the new element content structure or NULL on
  error.

  **Call shape [`xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L110258):**

  ```lm2
  document\xml\libxml2\xmlNewElementContent(input_name input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-764)

  Source: [valid.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L752) · [valid.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62b8cf8f1d21a52c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L117825)

  Load and parse an external subset.

  **Result:** the resulting xmlDtd or NULL in case of error.

  **Call shape [`xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L117825):**

  ```lm2
  document\xml\libxml2\xmlParseDTD(input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:11693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11693)

  Source: [parser.c:11684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11684) · [parser.h:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1542)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05b0ba6d58181955).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L119264)

  Parse a notation declaration. Always consumes '<!'.

  **Call shape [`xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L119264):**

  ```lm2
  document\xml\libxml2\xmlParseNotationDecl(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:5359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5359)

  Source: [parser.c:5339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5339) · [parserInternals.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52088940d4b447db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L119500)

  Parse an Notation attribute type.

  **Result:** the notation attribute tree built while parsing

  **Call shape [`xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L119500):**

  ```lm2
  document\xml\libxml2\xmlParseNotationType(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:5748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-5748)

  Source: [parser.c:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L5730) · [parserInternals.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8a800dfb6dc40326).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b0c2f4267011b5a)

  **Call form `xmlParserValidityError`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-889)

  Source: [xmlerror.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2b0c2f4267011b5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44bfd6f6e786babb)

  **Call form `xmlParserValidityWarning`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-913)

  Source: [xmlerror.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1032)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44bfd6f6e786babb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L111997)

  Remove the given attribute from the document's ID table.

  **Result:** -1 if the lookup failed and 0 otherwise.

  **Call shape [`xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L111997):**

  ```lm2
  document\xml\libxml2\xmlRemoveID(input_doc input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2394)

  Source: [valid.c:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2386) · [valid.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a222dd0bc0519ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L111984)

  Remove the given attribute from the Ref table maintained internally.

  **Result:** -1 if the lookup failed and 0 otherwise.

  **Call shape [`xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L111984):**

  ```lm2
  document\xml\libxml2\xmlRemoveRef(input_doc input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-2702)

  Source: [valid.c:2691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L2691) · [valid.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef22999403e11e0b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L109684)

  What to do when a notation declaration has been parsed.

  **Call shape [`xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L109684):**

  ```lm2
  document\xml\libxml2\xmlSAX2NotationDecl(input_ctx input_name input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SAX2.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FSAX2.c&lang=en#line-718)

  Source: [SAX2.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/SAX2.c#L709) · [SAX2.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69c77bfd4146912b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114999)

  Load and parse an external subset.

  **Result:** the resulting xmlDtd or NULL in case of error.

  **Call shape [`xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114999):**

  ```lm2
  document\xml\libxml2\xmlSAXParseDTD(input_sax input_publicId input_systemId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:11634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fparser.c&lang=en#line-11634)

  Source: [parser.c:11622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/parser.c#L11622) · [parser.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_91fce35a17373938).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Simple API for XML](https://en.wikipedia.org/wiki/Simple_API_for_XML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109877)

  This will dump the content of the element content definition Intended just for the debug routine

  **Call shape [`xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109877):**

  ```lm2
  document\xml\libxml2\xmlSnprintfElementContent(input_buf input_size input_content input_englob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-973)

  Source: [valid.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L961) · [valid.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8ea2527d2141e380).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109891)

  **Call shape [`xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L109891):**

  ```lm2
  document\xml\libxml2\xmlSprintfElementContent(input_buf input_content input_englob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-955)

  Source: [valid.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L166) · [valid.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9a58efbd621692e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L119956)

  Retrieve the validity status from the parser context

  **Result:** the flag value 1 if valid, 0 if no, and -1 in case of error

  **Call shape [`xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L119956):**

  ```lm2
  document\xml\libxml2\xmlTextReaderIsValid(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xmlreader.c:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-4679)

  Source: [xmlreader.c:4672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xmlreader.c#L4672) · [xmlreader.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8f7bfd51e23ef8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108220)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108220):**

  ```lm2
  document\xml\libxml2\xmlThrDefDoValidityCheckingDefaultValue(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-900)

  Source: [globals.c:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L892) · [parser.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_962e810c6d3a30d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108253)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L108253):**

  ```lm2
  document\xml\libxml2\xmlThrDefLoadExtDtdDefaultValue(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [globals.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1018)

  Source: [globals.c:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/globals.c#L1010) · [parser.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1447)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e28977792512ab6d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L116625)

  Validation based on the regexp support

  **Result:** 1 in case of success, 0 in case of error

  **Call shape [`xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L116625):**

  ```lm2
  document\xml\libxml2\xmlValidBuildContentModel(input_ctxt input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-597)

  Source: [valid.c:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L586) · [valid.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea5ae671f30e91b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L112508)

  Build/extend a list of potential children allowed by the content tree

  **Result:** the number of element in the list, or -1 in case of error.

  **Call shape [`xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L112508):**

  ```lm2
  document\xml\libxml2\xmlValidGetPotentialChildren(input_ctree input_names input_len input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6406)

  Source: [valid.c:6395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6395) · [valid.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1d19851a0f102a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L113408)

  only needed for `xmllint --insert`

  **Result:** the number of element in the list, or -1 in case of error. If
  the function returns the value `max` the caller is invited to grow the
  receiving array and retry.

  **Call shape [`xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L113408):**

  ```lm2
  document\xml\libxml2\xmlValidGetValidElements(input_prev input_next input_names input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:6472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-6472)

  Source: [valid.c:6446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L6446) · [valid.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96b95b90fd4e63b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L112220)

  Performs the validation-related extra step of the normalization of attribute values:

  **Result:** a new normalized string if normalization is needed, NULL
  otherwise. The caller must free the returned value.

  **Call shape [`xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L112220):**

  ```lm2
  document\xml\libxml2\xmlValidNormalizeAttributeValue(input_doc input_elem input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [valid.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fvalid.c&lang=en#line-3576)

  Source: [valid.c:3556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/valid.c#L3556) · [valid.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a081a2d4e63784d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
