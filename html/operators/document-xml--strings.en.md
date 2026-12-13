# Text, encodings and URIs

Text, encodings and URIs — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107014) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107329) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-strings"></a>
## Text, encodings and URIs

xmlChar normally stores UTF-8 bytes. Byte length, code-point count and URI representation length are distinct; encoding conversion and URI parsing have separate contexts.

### xmlChar strings

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | xmlChar/UTF-8 strings, appended text and a length bound. UTF8 variants select code points; ordinary byte variants count bytes. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L117759)

  Check if both strings are equal of have same content. Should be a bit more readable and faster than #xmlStrcmp

  **Result:** 1 if they are equal, 0 if they are different

  **Call shape [`xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L117759):**

  ```lm2
  document\xml\libxml2\xmlStrEqual(input_str1 input_str2)
  ```

  **C implementation:** [xmlstring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-157)

  Source: [xmlstring.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-147) · [xmlstring.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-77) · [LMX adapter: document.lm2:117750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa13314a3fb6dc9b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_270a2344c4baa1a8)

  **Call form `xmlStrPrintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [xmlstring.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-523)

  Source: [xmlstring.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-97) · [LMX description: scientific_formats_libxml2.lmx:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_libxml2.lmx&lang=en#line-1263) · [xmlstring.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_270a2344c4baa1a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L117687)

  Check if a QName is Equal to a given string

  **Result:** 1 if they are equal, 0 if they are different

  **Call shape [`xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L117687):**

  ```lm2
  document\xml\libxml2\xmlStrQEqual(input_pref input_name input_str)
  ```

  **C implementation:** [xmlstring.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-181)

  Source: [xmlstring.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-171) · [xmlstring.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-80) · [LMX adapter: document.lm2:117676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117676)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36f5904b5323596d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L111272)

  Formats `msg` and places result into `buf`.

  **Result:** the number of characters written to `buf` or -1 if an error occurs.

  **Call shape [`xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L111272):**

  ```lm2
  document\xml\libxml2\xmlStrVPrintf(input_buf input_len input_msg input_ap)
  ```

  **C implementation:** [xmlstring.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-549)

  Source: [xmlstring.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-539) · [xmlstring.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-102) · [LMX adapter: document.lm2:111259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be335a153c1b4179).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L117767)

  a strcasecmp for xmlChar's

  **Result:** the integer result of the comparison

  **Call shape [`xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L117767):**

  ```lm2
  document\xml\libxml2\xmlStrcasecmp(input_str1 input_str2)
  ```

  **C implementation:** [xmlstring.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-266)

  Source: [xmlstring.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-257) · [xmlstring.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-70) · [LMX adapter: document.lm2:117750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d0387037c39814e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L117825)

  a case-ignoring strstr for xmlChar's

  **Result:** the xmlChar * for the first occurrence or NULL.

  **Call shape [`xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L117825):**

  ```lm2
  document\xml\libxml2\xmlStrcasestr(input_str input_val)
  ```

  **C implementation:** [xmlstring.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-356)

  Source: [xmlstring.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-347) · [xmlstring.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-60) · [LMX adapter: document.lm2:117816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117816)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac0152d1a6c3b40b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L111288)

  a strcat for array of xmlChar's. Since they are supposed to be encoded in UTF-8 or an encoding with 8bit based chars, we assume a termination mark of '0'.

  **Result:** a new xmlChar * containing the concatenated string. The original
  `cur` is reallocated and should not be freed.

  **Call shape [`xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L111288):**

  ```lm2
  document\xml\libxml2\xmlStrcat(input_cur input_add)
  ```

  **C implementation:** [xmlstring.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-502)

  Source: [xmlstring.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-491) · [xmlstring.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-86) · [LMX adapter: document.lm2:111277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111277)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_086e88b7261d380d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110132)

  a strchr for xmlChar's

  **Result:** the xmlChar * for the first occurrence or NULL.

  **Call shape [`xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110132):**

  ```lm2
  document\xml\libxml2\xmlStrchr(input_str input_val)
  ```

  **C implementation:** [xmlstring.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-312)

  Source: [xmlstring.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-303) · [xmlstring.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-54) · [LMX adapter: document.lm2:110123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c2415519d978b070).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L117775)

  a strcmp for xmlChar's

  **Result:** the integer result of the comparison

  **Call shape [`xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L117775):**

  ```lm2
  document\xml\libxml2\xmlStrcmp(input_str1 input_str2)
  ```

  **C implementation:** [xmlstring.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-132)

  Source: [xmlstring.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-123) · [xmlstring.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-63) · [LMX adapter: document.lm2:117750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_80c56e302c2271be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L117574)

  xmlChar handling

  **Result:** a new xmlChar * or NULL

  **Call shape [`xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L117574):**

  ```lm2
  document\xml\libxml2\xmlStrdup(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  a strdup for array of xmlChar's. Since they are supposed to be
  encoded in UTF-8 or an encoding with 8bit based chars, we assume
  a termination mark of '0'.

  </details>

  **C implementation:** [xmlstring.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-72)

  Source: [xmlstring.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-63) · [xmlstring.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-36) · [LMX adapter: document.lm2:117567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73fc332b7e49213b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110211)

  Parse an attribute value and build a node list with text and entity reference nodes. The resulting nodes will be associated with the document if provided. The document is also used to look up entities.

  **Result:** a pointer to the first child or NULL if the value if empty
  or a memory allocation failed.

  **Call shape [`xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110211):**

  ```lm2
  document\xml\libxml2\xmlStringGetNodeList(input_doc input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  The input is not validated. Syntax errors or references to
  undeclared entities will be ignored silently with unspecified
  results.

  </details>

  **C implementation:** [tree.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1283)

  Source: [tree.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1265) · [tree.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1237) · [LMX adapter: document.lm2:110201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110201)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b22947def191a7fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110227)

  See #xmlStringGetNodeList.

  **Result:** a pointer to the first child or NULL if the value if empty
  or a memory allocation failed.

  **Call shape [`xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L110227):**

  ```lm2
  document\xml\libxml2\xmlStringLenGetNodeList(input_doc input_value input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [tree.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1257)

  Source: [tree.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1245) · [tree.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1240) · [LMX adapter: document.lm2:110216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4ed4bb22c3674c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L117800)

  length of a xmlChar's string

  **Result:** the number of xmlChar contained in the ARRAY.

  **Call shape [`xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L117800):**

  ```lm2
  document\xml\libxml2\xmlStrlen(input_str)
  ```

  **C implementation:** [xmlstring.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-405)

  Source: [xmlstring.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-397) · [xmlstring.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-84) · [LMX adapter: document.lm2:117793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117793)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de52a96810e94fae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L109966)

  a strncasecmp for xmlChar's

  **Result:** the integer result of the comparison

  **Call shape [`xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L109966):**

  ```lm2
  document\xml\libxml2\xmlStrncasecmp(input_str1 input_str2 input_len)
  ```

  **C implementation:** [xmlstring.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-289)

  Source: [xmlstring.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-279) · [xmlstring.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-73) · [LMX adapter: document.lm2:109955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5679d1cb3eac491).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L111305)

  a strncat for array of xmlChar's, it will extend `cur` with the len first bytes of `add`. Note that if `len` < 0 then this is an API error and NULL will be returned.

  **Result:** a new xmlChar *, the original `cur` is reallocated and should
  not be freed.

  **Call shape [`xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L111305):**

  ```lm2
  document\xml\libxml2\xmlStrncat(input_cur input_add input_len)
  ```

  **C implementation:** [xmlstring.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-423)

  Source: [xmlstring.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-410) · [xmlstring.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-89) · [LMX adapter: document.lm2:111293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111293)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44eeb0202e74805a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L109991)

  same as #xmlStrncat, but creates a new string. The original two strings are not freed. If `len` is < 0 then the length will be calculated automatically.

  **Result:** a new xmlChar * or NULL

  **Call shape [`xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L109991):**

  ```lm2
  document\xml\libxml2\xmlStrncatNew(input_str1 input_str2 input_len)
  ```

  **C implementation:** [xmlstring.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-465)

  Source: [xmlstring.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-454) · [xmlstring.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-93) · [LMX adapter: document.lm2:109979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109979)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_905bee83e9a3a61d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L109975)

  a strncmp for xmlChar's

  **Result:** the integer result of the comparison

  **Call shape [`xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L109975):**

  ```lm2
  document\xml\libxml2\xmlStrncmp(input_str1 input_str2 input_len)
  ```

  **C implementation:** [xmlstring.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-206)

  Source: [xmlstring.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-196) · [xmlstring.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-66) · [LMX adapter: document.lm2:109955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109955)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f5c8ebd314b52f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L109842)

  a strndup for array of xmlChar's

  **Result:** a new xmlChar * or NULL

  **Call shape [`xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L109842):**

  ```lm2
  document\xml\libxml2\xmlStrndup(input_cur input_len)
  ```

  **C implementation:** [xmlstring.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-50)

  Source: [xmlstring.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-42) · [xmlstring.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-42) · [LMX adapter: document.lm2:109833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109833)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7aebfb4fd836c669).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L117833)

  a strstr for xmlChar's

  **Result:** the xmlChar * for the first occurrence or NULL.

  **Call shape [`xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L117833):**

  ```lm2
  document\xml\libxml2\xmlStrstr(input_str input_val)
  ```

  **C implementation:** [xmlstring.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-330)

  Source: [xmlstring.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-321) · [xmlstring.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-57) · [LMX adapter: document.lm2:117816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117816)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_082919557b8527b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L109934)

  Extract a substring of a given string

  **Result:** the xmlChar * for the first occurrence or NULL.

  **Call shape [`xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L109934):**

  ```lm2
  document\xml\libxml2\xmlStrsub(input_str input_start input_len)
  ```

  **C implementation:** [xmlstring.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-382)

  Source: [xmlstring.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-372) · [xmlstring.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-50) · [LMX adapter: document.lm2:109923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109923)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_50eabf3aea988cd2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L117897)

  compares the two UCS4 values

  **Result:** result of the compare as with #xmlStrncmp

  **Call shape [`xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L117897):**

  ```lm2
  document\xml\libxml2\xmlUTF8Charcmp(input_utf1 input_utf2)
  ```

  **C implementation:** [xmlstring.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-752)

  Source: [xmlstring.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-744) · [xmlstring.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-133) · [LMX adapter: document.lm2:117888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117888)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_20ea24761e460def).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L117908)

  calculates the internal size of a UTF8 character

  **Result:** the numbers of bytes in the character, -1 on format error

  **Call shape [`xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L117908):**

  ```lm2
  document\xml\libxml2\xmlUTF8Size(input_utf)
  ```

  <a id="worked-capi_18d0684aa9520dc0"></a>
  **LMX example · `xmlUTF8Size`**

  Buffer `utf` starts with the Cyrillic letter “я” in UTF-8. Find the byte length of its first character.

  ```lm2
  int: bytes := document\xml\libxml2\xmlUTF8Size(utf)
  int: twoBytes := bytes = 2
  ```

  The letter “я” occupies two bytes. A result of −1 is an error and cannot be used as a length.

  **C implementation:** [xmlstring.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-723)

  Source: [xmlstring.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-716) · [xmlstring.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-131) · [LMX adapter: document.lm2:117901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117901)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_18d0684aa9520dc0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L117915)

  compute the length of an UTF8 string, it doesn't do a full UTF8 checking of the content of the string.

  **Result:** the number of characters in the string or -1 in case of error

  **Call shape [`xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L117915):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strlen(input_utf)
  ```

  **C implementation:** [xmlstring.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-770)

  Source: [xmlstring.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-762) · [xmlstring.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-129) · [LMX adapter: document.lm2:117901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117901)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b16970308d927675).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L117928)

  a function to provide the relative location of a UTF8 char

  **Result:** the relative character position of the desired char
  or -1 if not found

  **Call shape [`xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L117928):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strloc(input_utf input_utfchar)
  ```

  **C implementation:** [xmlstring.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-1023)

  Source: [xmlstring.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-1014) · [xmlstring.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-122) · [LMX adapter: document.lm2:117919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117919)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0609ab043ebf7d5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L109868)

  a strndup for array of UTF8's

  **Result:** a new UTF8 * or NULL

  **Call shape [`xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L109868):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strndup(input_utf input_len)
  ```

  **C implementation:** [xmlstring.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-967)

  Source: [xmlstring.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-959) · [xmlstring.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-116) · [LMX adapter: document.lm2:109859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109859)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2bdef006426d5e21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L109881)

  a function to provide the equivalent of fetching a character from a string array

  **Result:** a pointer to the UTF8 character or NULL

  **Call shape [`xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L109881):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strpos(input_utf input_pos)
  ```

  **C implementation:** [xmlstring.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-991)

  Source: [xmlstring.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-982) · [xmlstring.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-119) · [LMX adapter: document.lm2:109872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109872)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e44131584af129e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L109855)

  storage size of an UTF8 string the behaviour is not guaranteed if the input string is not UTF-8

  **Result:** the storage size of
  the first 'len' characters of ARRAY

  **Call shape [`xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L109855):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsize(input_utf input_len)
  ```

  **C implementation:** [xmlstring.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-933)

  Source: [xmlstring.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-922) · [xmlstring.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-113) · [LMX adapter: document.lm2:109846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109846)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ed7f98e57e0be874).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L109950)

  Create a substring from a given UTF-8 string

  **Result:** a pointer to a newly created string or NULL if the
  start index is out of bounds or a memory allocation failed.
  If len is too large, the result is truncated.

  **Call shape [`xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L109950):**

  ```lm2
  document\xml\libxml2\xmlUTF8Strsub(input_utf input_start input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a substring from a given UTF-8 string

  Note: positions are given in units of UTF-8 chars

  </details>

  **C implementation:** [xmlstring.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-1060)

  Source: [xmlstring.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-1047) · [xmlstring.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-125) · [LMX adapter: document.lm2:109938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109938)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2923cdce4889d9e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L110476)

  Export a few useful functions

  **Result:** the number of bytes written or an xmlCharEncError code.

  **Call shape [`xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L110476):**

  ```lm2
  document\xml\libxml2\xmlUTF8ToIsolat1(input_out input_outlen input_in input_inlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Take a block of UTF-8 chars in and try to convert it to an ISO Latin 1
  block of chars out.

  The value of `inlen` after return is the number of bytes consumed.
  The value of `outlen` after return is the number of bytes produced.

  </details>

  **C implementation:** [encoding.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2478)

  Source: [encoding.c:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2464) · [encoding.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-321) · [LMX adapter: document.lm2:110453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110453)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af0f43f420a74ae5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="example-capi_de52a96810e94fae"></a>
#### LMX example · `xmlStrlen`

Store `café` in UTF-8 followed by a zero byte. Use LibXML2 to measure the `xmlChar` string.

```lm2
Utf8ByteCount:
    const: @document\xml\libxml2\xmlChar: text
    return: int
    run:
        return: document\xml\libxml2\xmlStrlen(text)
```

Four letters take 5 bytes because é occupies two. The terminating zero is excluded.

[`xmlStrlen`](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de52a96810e94fae) · [Reference inputs](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2#L60)

**Practical examples**

- [Read an XML attribute from memory](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#scenario-more_data_libxml_attribute)

### Encodings and conversion

| Arguments | Meaning and use |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Encoding-conversion input/output and available lengths; after the call, inlen/outlen reports consumed/written lengths. Handler and its contexts retain converter state. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107919)

  Interfaces for encoding names and aliases.

  **Result:** 0 in case of success, -1 in case of error.

  **Call shape [`xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107919):**

  ```lm2
  document\xml\libxml2\xmlAddEncodingAlias(input_name input_alias)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Registers an alias `alias` for an encoding named `name`. Existing
  aliases will be overwritten.

  deprecated: This function modifies global state and is not
  thread-safe. See #xmlCtxtSetCharEncConvImpl for an alternative.

  </details>

  **C implementation:** [encoding.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-512)

  Source: [encoding.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-500) · [encoding.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-275) · [LMX adapter: document.lm2:107910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107910)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f06e9e4523197d9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L118334)

  Releases an xmlCharEncodingHandler. Must be called after a handler is no longer in use.

  **Result:** 0.

  **Call shape [`xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L118334):**

  ```lm2
  document\xml\libxml2\xmlCharEncCloseFunc(input_handler)
  ```

  **C implementation:** [encoding.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2192)

  Source: [encoding.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2184) · [encoding.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-319) · [LMX adapter: document.lm2:118327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118327)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0b6961b7f19fcd01).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L111216)

  DEPERECATED: Don't use.

  **Result:** the number of bytes written or an xmlCharEncError code.

  **Call shape [`xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L111216):**

  ```lm2
  document\xml\libxml2\xmlCharEncFirstLine(input_handler input_out input_in)
  ```

  **C implementation:** [encoding.c:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1777)

  Source: [encoding.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1768) · [encoding.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-315) · [LMX adapter: document.lm2:111205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111205)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dc45835bec64314b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L111231)

  Generic front-end for input encoding conversion.

  **Result:** the number of bytes written or an xmlCharEncError code.

  **Call shape [`xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L111231):**

  ```lm2
  document\xml\libxml2\xmlCharEncInFunc(input_handler input_out input_in)
  ```

  **C implementation:** [encoding.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1893)

  Source: [encoding.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1884) · [encoding.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-310) · [LMX adapter: document.lm2:111220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111220)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69021894180b661d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108765)

  Create a custom xmlCharEncodingHandler.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108765):**

  ```lm2
  document\xml\libxml2\xmlCharEncNewCustomHandler(input_name input_input input_output input_ctxtDtor input_inputCtxt input_outputCtxt input_out)
  ```

  **C implementation:** [encoding.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-766)

  Source: [encoding.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-753) · [encoding.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-267) · [LMX adapter: document.lm2:108746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108746)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_936f6865494221b9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L111240)

  Generic front-end for output encoding conversion.

  **Result:** the number of bytes written or an xmlCharEncError code.

  **Call shape [`xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L111240):**

  ```lm2
  document\xml\libxml2\xmlCharEncOutFunc(input_handler input_out input_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A first call with `in` set to NULL has to be made to write a BOM.

  When using GNU libiconv, unsupported characters in the output
  encoding will be automatically replaced with a numeric character
  reference.

  </details>

  **C implementation:** [encoding.c:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2100)

  Source: [encoding.c:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2085) · [encoding.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-305) · [LMX adapter: document.lm2:111220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111220)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_002495ed92ab664a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L108011)

  Checks `utf` for being valid UTF-8. `utf` is assumed to be null-terminated. This function is not super-strict, as it will allow longer UTF-8 sequences than necessary. Note that Java is capable of producing these sequences if provoked. Also note, this routine checks for the 4-byte maximum size, but does not check for 0x10ffff maximum value.

  **Result:** value: true if `utf` is valid.

  **Call shape [`xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L108011):**

  ```lm2
  document\xml\libxml2\xmlCheckUTF8(input_utf)
  ```

  **C implementation:** [xmlstring.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-881)

  Source: [xmlstring.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-869) · [xmlstring.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-111) · [LMX adapter: document.lm2:108001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e06489fb5decf4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116881)

  Cleanup the memory allocated for the char encoding support, it unregisters all the encoding handlers and the aliases.

  **Call shape [`xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116881):**

  ```lm2
  document\xml\libxml2\xmlCleanupCharEncodingHandlers()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function will be made private. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have call cleanup functions at all.

  </details>

  **C implementation:** [encoding.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-840)

  Source: [encoding.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-829) · [encoding.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-240) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d68206ca6f8d9f83).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116887)

  Unregisters all aliases.

  **Call shape [`xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116887):**

  ```lm2
  document\xml\libxml2\xmlCleanupEncodingAliases()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function modifies global state and is not
  thread-safe. See #xmlCtxtSetCharEncConvImpl for an alternative.

  </details>

  **C implementation:** [encoding.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-446)

  Source: [encoding.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-438) · [encoding.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-290) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d62ee66691fe2a93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108785)

  Find or create a handler matching the encoding. The following converters are looked up in order:

  **Result:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING or another
  xmlParserErrors error code.

  **Call shape [`xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108785):**

  ```lm2
  document\xml\libxml2\xmlCreateCharEncodingHandler(input_name input_flags input_impl input_implCtxt input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - Built-in handler (UTF-8, UTF-16, ISO-8859-1, ASCII)
  - Custom implementation if provided
  - User-registered global handler (deprecated)
  - iconv if enabled
  - ICU if enabled

  The handler must be closed with #xmlCharEncCloseFunc.

  If the encoding is UTF-8, a NULL handler and no error code will
  be returned.

  `flags` can contain XML_ENC_INPUT, XML_ENC_OUTPUT or both.

  since: 2.14.0

  </details>

  **C implementation:** [encoding.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1064)

  Source: [encoding.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1036) · [encoding.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-252) · [LMX adapter: document.lm2:108770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_253dc1cb247ac728).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107760)

  Unregisters an encoding alias.

  **Result:** 0 in case of success, -1 in case of error.

  **Call shape [`xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107760):**

  ```lm2
  document\xml\libxml2\xmlDelEncodingAlias(input_alias)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function modifies global state and is not
  thread-safe. See #xmlCtxtSetCharEncConvImpl for an alternative.

  </details>

  **C implementation:** [encoding.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-584)

  Source: [encoding.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-574) · [encoding.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-284) · [LMX adapter: document.lm2:107753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107753)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_927097622dc2e555).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108866)

  Interfaces directly used by the parsers.

  **Result:** a xmlCharEncoding value.

  **Call shape [`xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L108866):**

  ```lm2
  document\xml\libxml2\xmlDetectCharEncoding(input_in input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Guess the encoding of the entity using the first bytes of the entity content
  according to the non-normative appendix F of the XML-1.0 recommendation.

  </details>

  **C implementation:** [encoding.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-390)

  Source: [encoding.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-380) · [encoding.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-296) · [LMX adapter: document.lm2:108856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108856)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_36a19c89355d149d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107930)

  If the encoding is UTF-8, this will return a no-op handler that shouldn't be used.

  **Result:** the handler or NULL if no handler was found or an error
  occurred.

  **Call shape [`xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107930):**

  ```lm2
  document\xml\libxml2\xmlFindCharEncodingHandler(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlOpenCharEncodingHandler which has better error
  reporting.

  </details>

  **C implementation:** [encoding.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1187)

  Source: [encoding.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1175) · [encoding.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-260) · [LMX adapter: document.lm2:107923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107923)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4016865a9b578093).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L120779)

  **Result:** the handler or NULL if no handler was found or an error
  occurred.

  **Call shape [`xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L120779):**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingHandler(input_enc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlLookupCharEncodingHandler which has better error
  reporting.

  </details>

  **C implementation:** [encoding.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1029)

  Source: [encoding.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1020) · [encoding.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-258) · [LMX adapter: document.lm2:120773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120773)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e480ab7da54cbb15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L120769)

  The "canonical" name for XML encoding. C.f. http://www.w3.org/TR/REC-xml#charencoding Section 4.3.3 Character Encoding in Entities

  **Result:** the canonical name for the given encoding.

  **Call shape [`xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L120769):**

  ```lm2
  document\xml\libxml2\xmlGetCharEncodingName(input_enc)
  ```

  **C implementation:** [encoding.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-663)

  Source: [encoding.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-654) · [encoding.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-294) · [LMX adapter: document.lm2:120761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120761)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26caef7bc44d6688).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107771)

  Lookup an encoding name for the given alias.

  **Result:** NULL if not found, otherwise the original name.

  **Call shape [`xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L107771):**

  ```lm2
  document\xml\libxml2\xmlGetEncodingAlias(input_alias)
  ```

  <a id="worked-capi_9761a43d5524b898"></a>
  **LMX example · `xmlGetEncodingAlias`**

  Save the address returned by `xmlGetEncodingAlias` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\XML_DEPRECATED_const_char: address := document\xml\libxml2\xmlGetEncodingAlias(alias)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is not thread-safe.

  </details>

  **C implementation:** [encoding.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-473)

  Source: [encoding.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-464) · [encoding.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-287) · [LMX adapter: document.lm2:107764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107764)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9761a43d5524b898).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L108882)

  Read the first UTF8 character from `utf`

  **Result:** the char value or -1 in case of error, and sets *len to
  the actual number of bytes consumed (0 in case of error)

  **Call shape [`xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L108882):**

  ```lm2
  document\xml\libxml2\xmlGetUTF8Char(input_utf input_len)
  ```

  **C implementation:** [xmlstring.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-812)

  Source: [xmlstring.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-801) · [xmlstring.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-108) · [LMX adapter: document.lm2:108871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108871)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c8fad6736efc1cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116921)

  Interfaces for encoding handlers.

  **Call shape [`xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116921):**

  ```lm2
  document\xml\libxml2\xmlInitCharEncodingHandlers()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Alias for #xmlInitParser.

  </details>

  **C implementation:** [encoding.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-813)

  Source: [encoding.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-809) · [encoding.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-232) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e212ace04a05b805).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L110466)

  Take a block of ISO Latin 1 chars in and try to convert it to an UTF-8 block of chars out.

  **Result:** the number of bytes written or an xmlCharEncError code.

  **Call shape [`xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L110466):**

  ```lm2
  document\xml\libxml2\xmlIsolat1ToUTF8(input_out input_outlen input_in input_inlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The value of `inlen` after return is the number of bytes consumed.
  The value of `outlen` after return is the number of bytes produced.

  </details>

  **C implementation:** [encoding.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2375)

  Source: [encoding.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-2361) · [encoding.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-332) · [LMX adapter: document.lm2:110453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110453)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c6ded24621516cbe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L116648)

  Find or create a handler matching the encoding. The following converters are looked up in order:

  **Result:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING or another
  xmlParserErrors error code.

  **Call shape [`xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L116648):**

  ```lm2
  document\xml\libxml2\xmlLookupCharEncodingHandler(input_enc input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - Built-in handler (UTF-8, UTF-16, ISO-8859-1, ASCII)
  - User-registered global handler (deprecated)
  - iconv if enabled
  - ICU if enabled

  The handler must be closed with #xmlCharEncCloseFunc.

  If the encoding is UTF-8, a NULL handler and no error code will
  be returned.

  since: 2.13.0

  </details>

  **C implementation:** [encoding.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-985)

  Source: [encoding.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-963) · [encoding.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-245) · [LMX adapter: document.lm2:116639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116639)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7721ce9572e7041a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108817)

  Create and registers an xmlCharEncodingHandler.

  **Result:** the xmlCharEncodingHandler created (or NULL in case of error).

  **Call shape [`xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108817):**

  ```lm2
  document\xml\libxml2\xmlNewCharEncodingHandler(input_name input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function modifies global state and is not
  thread-safe. See #xmlCtxtSetCharEncConvImpl for an alternative.

  </details>

  **C implementation:** [encoding.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-701)

  Source: [encoding.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-689) · [encoding.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-263) · [LMX adapter: document.lm2:108806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108806)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_88fec74312352efe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108576)

  Find or create a handler matching the encoding. The following converters are looked up in order:

  **Result:** XML_ERR_OK, XML_ERR_UNSUPPORTED_ENCODING or another
  xmlParserErrors error code.

  **Call shape [`xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108576):**

  ```lm2
  document\xml\libxml2\xmlOpenCharEncodingHandler(input_name input_output input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - Built-in handler (UTF-8, UTF-16, ISO-8859-1, ASCII)
  - User-registered global handler (deprecated)
  - iconv if enabled
  - ICU if enabled

  The handler must be closed with #xmlCharEncCloseFunc.

  If the encoding is UTF-8, a NULL handler and no error code will
  be returned.

  since: 2.13.0

  </details>

  **C implementation:** [encoding.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1168)

  Source: [encoding.c:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-1145) · [encoding.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-248) · [LMX adapter: document.lm2:108565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108565)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0f194dafd062a650).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L118323)

  Register the char encoding handler.

  **Call shape [`xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L118323):**

  ```lm2
  document\xml\libxml2\xmlRegisterCharEncodingHandler(input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function modifies global state and is not
  thread-safe. See #xmlCtxtSetCharEncConvImpl for an alternative.

  </details>

  **C implementation:** [encoding.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-870)

  Source: [encoding.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fencoding.c&lang=en#line-861) · [encoding.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fencoding.h&lang=en#line-243) · [LMX adapter: document.lm2:118317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118317)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_225bbcc8f281df57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### URIs and text representation

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | A URI/path and base URI for resolution, or text to represent with quotes. Pbuf/psize receives the constructed string and its size. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L107156)

  Append a piece of text to the end of a list

  **Call shape [`apr_text_append`](../../docs/core_catalog/bindings/document.lm2#L107156):**

  ```lm2
  document\xml\apr_util\text_append(input_p input_hdr input_text)
  ```

  **C implementation:** [apr_xml.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-572)

  Source: [apr_xml.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-71) · [LMX adapter: document.lm2:107147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107147) · [apr_xml.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-77) · [LMX adapter: document.lm2:107147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_19c7d87691b5cabe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107126)

  return the URI's (existing) index, or insert it and return a new index

  **Result:** int The uri's index

  **Call shape [`apr_xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107126):**

  ```lm2
  document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
  ```

  **C implementation:** [apr_xml.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-991)

  Source: [apr_xml.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-329) · [LMX adapter: document.lm2:107117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107117) · [apr_xml.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-335) · [LMX adapter: document.lm2:107117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6d7106be78076d98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107184)

  Quote an XML element

  **Call shape [`apr_xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107184):**

  ```lm2
  document\xml\apr_util\xml_quote_elem(input_p input_elem)
  ```

  **C implementation:** [apr_xml.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-925)

  Source: [apr_xml.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-320) · [LMX adapter: document.lm2:107177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107177) · [apr_xml.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-325) · [LMX adapter: document.lm2:107177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c30dc69229a2cc40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107142)

  quote an XML string Replace '\<', '\>', and '\&' with '\<', '\>', and '\&'.

  **Result:** The quoted string

  **Call shape [`apr_xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107142):**

  ```lm2
  document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If the string does not contain special characters, it is not
  duplicated into the pool and the original string is returned.

  </details>

  **C implementation:** [apr_xml.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-606)

  Source: [apr_xml.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-307) · [LMX adapter: document.lm2:107131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107131) · [apr_xml.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-317) · [LMX adapter: document.lm2:107131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_029c5d43f01e7863).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107222)

  Converts an XML element tree to flat text

  **Call shape [`apr_xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107222):**

  ```lm2
  document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
  ```

  **C implementation:** [apr_xml.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-959)

  Source: [apr_xml.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-269) · [LMX adapter: document.lm2:107203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107203) · [apr_xml.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-286) · [LMX adapter: document.lm2:107203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107203)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c835d7d0cd1f2cf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L117498)

  See #xmlBuildRelativeURISafe.

  **Result:** a new URI string (to be freed by the caller) or NULL in case
  error.

  **Call shape [`xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L117498):**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURI(input_URI input_base)
  ```

  **C implementation:** [uri.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2720)

  Source: [uri.c:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2711) · [uri.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-66) · [LMX adapter: document.lm2:117489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117489)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72ab821f655ecfad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110007)

  Expresses the URI of the reference in terms relative to the base. Some examples of this operation include:

  **Result:** 0 on success, -1 if a memory allocation failed or an error
  code if URI or base are invalid.

  **Call shape [`xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110007):**

  ```lm2
  document\xml\libxml2\xmlBuildRelativeURISafe(input_URI input_base input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  base = "http://site1.com/docs/book1.html"
  URI input                        URI returned
  http://site1.com/docs/pic1.gif   pic1.gif
  http://site2.com/docs/pic1.gif   http://site2.com/docs/pic1.gif

  base = "docs/book1.html"
  URI input                        URI returned
  docs/pic1.gif                    pic1.gif
  docs/img/pic1.gif                img/pic1.gif
  img/pic1.gif                     ../img/pic1.gif
  http://site1.com/docs/pic1.gif   http://site1.com/docs/pic1.gif

  since: 2.13.0

  </details>

  **C implementation:** [uri.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2491)

  Source: [uri.c:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2466) · [uri.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-62) · [LMX adapter: document.lm2:109996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_016952d38ed81dfa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L117507)

  Computes he final URI of the reference done by checking that the given URI is valid, and building the final URI using the base URI. This is processed according to section 5.2 of the RFC 2396

  **Result:** a new URI string (to be freed by the caller) or NULL in case
  of error.

  **Call shape [`xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L117507):**

  ```lm2
  document\xml\libxml2\xmlBuildURI(input_URI input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.2. Resolving Relative References to Absolute Form

  </details>

  **C implementation:** [uri.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2336)

  Source: [uri.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2322) · [uri.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-59) · [LMX adapter: document.lm2:117489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117489)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_12c77ceb64ec9e5d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110017)

  Computes he final URI of the reference done by checking that the given URI is valid, and building the final URI using the base URI. This is processed according to section 5.2 of the RFC 2396

  **Result:** 0 on success, -1 if a memory allocation failed or an error
  code if URI or base are invalid.

  **Call shape [`xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110017):**

  ```lm2
  document\xml\libxml2\xmlBuildURISafe(input_URI input_base input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  5.2. Resolving Relative References to Absolute Form

  since: 2.13.0

  </details>

  **C implementation:** [uri.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1972)

  Source: [uri.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1955) · [uri.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-55) · [LMX adapter: document.lm2:109996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c5a614fdf0418b2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L117663)

  Prepares a path.

  **Result:** the escaped path.

  **Call shape [`xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L117663):**

  ```lm2
  document\xml\libxml2\xmlCanonicPath(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the path contains the substring "://", it is considered a
  Legacy Extended IRI. Characters which aren't allowed in URIs are
  escaped.

  Otherwise, the path is considered a filesystem path which is
  copied without modification.

  The caller is responsible for freeing the memory occupied
  by the returned string. If there is insufficient memory available, or the
  argument is NULL, the function returns NULL.

  </details>

  **C implementation:** [uri.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2746)

  Source: [uri.c:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2728) · [uri.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-98) · [LMX adapter: document.lm2:117656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0231e9645092f7a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L107782)

  a strdup for char's to xmlChar's

  **Result:** a new xmlChar * or NULL

  **Call shape [`xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L107782):**

  ```lm2
  document\xml\libxml2\xmlCharStrdup(input_cur)
  ```

  <a id="worked-capi_6308e3c5fe1dee6c"></a>
  **LMX example · `xmlCharStrdup`**

  Save the address returned by `xmlCharStrdup` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlChar: address := document\xml\libxml2\xmlCharStrdup(cur)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xmlstring.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-115)

  Source: [xmlstring.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-107) · [xmlstring.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-48) · [LMX adapter: document.lm2:107775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107775)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6308e3c5fe1dee6c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L108438)

  a strndup for char's to xmlChar's

  **Result:** a new xmlChar * or NULL

  **Call shape [`xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L108438):**

  ```lm2
  document\xml\libxml2\xmlCharStrndup(input_cur input_len)
  ```

  **C implementation:** [xmlstring.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-89)

  Source: [xmlstring.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlstring.c&lang=en#line-80) · [xmlstring.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlstring.h&lang=en#line-45) · [LMX adapter: document.lm2:108429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108429)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6326a010e1d69ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L117122)

  Simply creates an empty xmlURI

  **Result:** the new structure or NULL in case of error

  **Call shape [`xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L117122):**

  ```lm2
  document\xml\libxml2\xmlCreateURI()
  ```

  **C implementation:** [uri.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1058)

  Source: [uri.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1052) · [uri.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-53) · [LMX adapter: document.lm2:117115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0842d5ce2fd8a4b5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L120325)

  Free up the xmlURI struct

  **Call shape [`xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L120325):**

  ```lm2
  document\xml\libxml2\xmlFreeURI(input_uri)
  ```

  **C implementation:** [uri.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1412)

  Source: [uri.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1406) · [uri.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-96) · [LMX adapter: document.lm2:120320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120320)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4f3525e4a6a0580f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L117448)

  Applies the 5 normalization steps to a path string--that is, RFC 2396 Section 5.2, steps 6.c through 6.g.

  **Result:** 0 or an error code

  **Call shape [`xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L117448):**

  ```lm2
  document\xml\libxml2\xmlNormalizeURIPath(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normalization occurs directly on the string, no new allocation is done

  </details>

  **C implementation:** [uri.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1555)

  Source: [uri.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1545) · [uri.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-92) · [LMX adapter: document.lm2:117441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_592642c3c720b5cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L117672)

  Constructs an URI expressing the existing path

  **Result:** a new URI, or a duplicate of the path parameter if the
  construction fails. The caller is responsible for freeing the memory
  occupied by the returned string. If there is insufficient memory available,
  or the argument is NULL, the function returns NULL.

  **Call shape [`xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L117672):**

  ```lm2
  document\xml\libxml2\xmlPathToURI(input_path)
  ```

  **C implementation:** [uri.c:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2780)

  Source: [uri.c:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-2770) · [uri.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-100) · [LMX adapter: document.lm2:117656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ea9167fab546dc19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L109226)

  Prints the URI in the stream `stream`.

  **Call shape [`xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L109226):**

  ```lm2
  document\xml\libxml2\xmlPrintURI(input_stream input_uri)
  ```

  **C implementation:** [uri.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1367)

  Source: [uri.c:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1360) · [uri.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-82) · [LMX adapter: document.lm2:109219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109219)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b33e88d009e323fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L117812)

  Escaping routine, does not do validity checks ! It will try to escape the chars needing this, but this is heuristic based it's impossible to be sure.

  **Result:** an copy of the string, but escaped

  **Call shape [`xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L117812):**

  ```lm2
  document\xml\libxml2\xmlURIEscape(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  25 May 2001
  Uses #xmlParseURI and #xmlURIEscapeStr to try to escape correctly
  according to RFC2396.
  - Carl Douglas

  </details>

  **C implementation:** [uri.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1713)

  Source: [uri.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1700) · [uri.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-94) · [LMX adapter: document.lm2:117804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7d42dae1074369c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L117789)

  This routine escapes a string to hex, ignoring unreserved characters a-z, A-Z, 0-9, "-._~", a few sub-delims "!*'()", the gen-delim "@" (why?) and the characters in the exception list.

  **Result:** a new escaped string or NULL in case of error.

  **Call shape [`xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L117789):**

  ```lm2
  document\xml\libxml2\xmlURIEscapeStr(input_str input_list)
  ```

  **C implementation:** [uri.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1637)

  Source: [uri.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1627) · [uri.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-85) · [LMX adapter: document.lm2:117779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb2c6f4fcae52494).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108560)

  Unescaping routine, but does not check that the string is an URI. The output is a direct unsigned char translation of %XX values (no encoding) Note that the length of the result can only be smaller or same size as the input string.

  **Result:** a copy of the string, but unescaped, will return NULL only in case
  of error

  **Call shape [`xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108560):**

  ```lm2
  document\xml\libxml2\xmlURIUnescapeString(input_str input_len input_target)
  ```

  **C implementation:** [uri.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1580)

  Source: [uri.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Furi.c&lang=en#line-1567) · [uri.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Furi.h&lang=en#line-88) · [LMX adapter: document.lm2:108547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108547)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5137affe8ae9254).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Uniform Resource Identifier](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
